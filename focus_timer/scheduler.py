"""Recurring reminder scheduler.

Runs the timing loop on a worker thread using an interruptible wait so that
stop() takes effect promptly and idle CPU stays near zero. The wait function is
injectable so the loop can be driven deterministically in tests without threads
or real sleeps.
"""

import threading
from collections.abc import Callable


class Scheduler:
    def __init__(
        self,
        interval_seconds: int,
        on_fire: Callable[[], None],
        wait: Callable[[float], bool] | None = None,
    ):
        self.interval_seconds = interval_seconds
        self.on_fire = on_fire
        self._stop_event = threading.Event()
        # wait(timeout) -> True if a stop was requested during the wait, else False.
        self._wait = wait or self._stop_event.wait
        self._thread: threading.Thread | None = None
        self._snooze_seconds: int | None = None

    def start(self) -> None:
        self._stop_event.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def _run(self) -> None:
        while not self._stop_event.is_set():
            timeout = self._snooze_seconds or self.interval_seconds
            self._snooze_seconds = None
            stopped = self._wait(timeout)
            if stopped:
                break
            self.on_fire()

    def snooze(self, minutes: int) -> None:
        """Delay the next reminder without ending the session."""
        self._snooze_seconds = minutes * 60

    def stop(self) -> None:
        self._stop_event.set()
