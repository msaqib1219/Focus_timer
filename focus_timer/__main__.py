"""Entrypoint: `python -m focus_timer`.

Parses CLI options, validates the interval, and launches a focus session.
Usage: python -m focus_timer [--task "..."] [--interval MINUTES] [--no-gui]

When run in GUI mode with neither --task nor --interval given, a start dialog
collects them instead.
"""

import argparse
import sys

from focus_timer import app
from focus_timer.config import DEFAULT_INTERVAL_MINUTES, parse_interval


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="focus-timer",
        description="Remind yourself to stay focused on a task at a recurring interval.",
    )
    parser.add_argument("--task", default=None, help="The task/goal to stay focused on.")
    parser.add_argument(
        "--interval",
        default=None,
        help=f"Reminder interval in minutes (default: {DEFAULT_INTERVAL_MINUTES}).",
    )
    parser.add_argument(
        "--no-gui",
        action="store_true",
        help="Use the console fallback instead of the desktop GUI.",
    )
    args = parser.parse_args(argv)
    use_gui = not args.no_gui

    # GUI mode with no options: let the start dialog collect task + interval.
    if use_gui and args.task is None and args.interval is None:
        try:
            from focus_timer.ui import start_dialog

            selection = start_dialog.prompt()
            if selection is None:
                return 0  # user cancelled
            task, interval_seconds = selection
            app.run(interval_seconds=interval_seconds, task=task, use_gui=True)
            return 0
        except Exception:
            pass  # dialog unavailable → fall through to defaults/console

    try:
        interval_seconds = parse_interval(args.interval or DEFAULT_INTERVAL_MINUTES)
    except ValueError as exc:
        parser.error(str(exc))  # prints message + exits non-zero

    app.run(interval_seconds=interval_seconds, task=args.task, use_gui=use_gui)
    return 0


if __name__ == "__main__":
    sys.exit(main())
