"""Console fallback: print reminders to the terminal."""

import sys


def show(message: str, bell: bool = True) -> None:
    prefix = "\a" if bell else ""
    print(f"{prefix}\N{BELL} {message}", flush=True)


def notice(message: str) -> None:
    print(message, file=sys.stderr, flush=True)
