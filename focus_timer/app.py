"""Wires the session, scheduler, and UI together into a runnable app."""

import time

from focus_timer import reminder
from focus_timer.config import SNOOZE_MINUTES
from focus_timer.scheduler import Scheduler
from focus_timer.session import FocusSession
from focus_timer.ui import console


def run(interval_seconds: int, task: str | None = None, use_gui: bool = True) -> None:
    """Start a focus session and block until the user stops it."""
    session = FocusSession(interval_seconds=interval_seconds, task=task)

    if use_gui:
        try:
            _run_gui(session)
            return
        except Exception as exc:  # tray/tkinter unavailable → fall back
            console.notice(f"GUI unavailable ({exc}); falling back to console mode.")

    _run_console(session)


def _format_interval(seconds: int) -> str:
    if seconds < 60:
        return f"every {seconds} sec"
    return f"every {seconds / 60:g} min"


def _run_console(session: FocusSession) -> None:
    def on_fire() -> None:
        console.show(reminder.build_message(session.task))

    scheduler = Scheduler(session.interval_seconds, on_fire)
    session.start()
    scheduler.start()
    console.notice(
        f"Focus Timer running ({_format_interval(session.interval_seconds)}). "
        "Press Ctrl+C to stop."
    )
    try:
        while session.is_active:
            # Block the main thread until interrupted; scheduler runs on its own thread.
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        session.stop()
        scheduler.stop()
        console.notice("Focus Timer stopped.")


def _run_gui(session: FocusSession) -> None:
    # Imported lazily so console-only environments never need tkinter/pystray.
    from focus_timer.ui import popup, tray

    root = popup.create_root()  # hidden tkinter root that owns the event loop

    def on_fire() -> None:
        # Marshal popup creation onto the tkinter main thread.
        root.after(0, lambda: popup.show(
            root,
            reminder.build_message(session.task),
            on_yes=lambda: None,
            on_snooze=lambda: scheduler.snooze(SNOOZE_MINUTES),
        ))

    scheduler = Scheduler(session.interval_seconds, on_fire)

    def stop() -> None:
        session.stop()
        scheduler.stop()
        root.after(0, root.destroy)

    session.start()
    scheduler.start()
    tray_icon = tray.create(session, on_stop=stop)
    tray_icon.run_detached()  # tray runs in its own thread; tkinter owns main loop
    try:
        root.mainloop()
    finally:
        session.stop()
        scheduler.stop()
        tray_icon.stop()
