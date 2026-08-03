# Quickstart: Focus Reminder App

**Feature**: 001-focus-reminder | **Date**: 2026-07-26

## Prerequisites

- Python 3.11+ and [`uv`](https://docs.astral.sh/uv/).
- A desktop environment with a system tray for the full GUI experience. Headless/SSH works via the console fallback (`--no-gui`).
- Linux tray note: a system-tray/AppIndicator must be running for the tray icon to appear.

## Install

```bash
uv sync                 # install dependencies from pyproject.toml
```

Dependencies added by this feature: `pystray`, `Pillow` (runtime); `pytest` (dev). `tkinter` ships with standard CPython.

## Run

Full GUI (tray icon + popup reminders):

```bash
uv run python -m focus_timer
# or the shim:
uv run python main.py
```

With options (skips the start dialog):

```bash
uv run python -m focus_timer --task "Write the report" --interval 25
```

Console fallback (headless / over SSH):

```bash
uv run python -m focus_timer --task "Deep work" --interval 20 --no-gui
```

Stop the session from the tray menu (**Quit**), or press `Ctrl+C` in the console.

## Verify (maps to acceptance scenarios)

1. **Timed reminder (US1 / FR-001)**: Start with `--interval 1`. Within ~1 min + 5 s, a popup (or console line) appears asking if you're still focused.
2. **Task in message (US2 / FR-004)**: Start with `--task "Write report"`. The reminder text includes `Write report`.
3. **Generic prompt (FR-005)**: Start with no task. The reminder reads `Are you still focused on your task?`.
4. **Repeat until stopped (FR-009)**: Do nothing after the first reminder; a second appears one interval later.
5. **Snooze**: Click **Snooze**; the next reminder is delayed by ~5 min (not one full interval).
6. **Stop (FR-003)**: Quit from the tray (or Ctrl+C); no further reminders appear.
7. **Invalid interval (FR-007)**: Start with `--interval 0` (or `abc`). The app rejects it with a clear message.
8. **Fallback (FR-008)**: Run with `--no-gui`; reminders print to the terminal.

## Run tests

```bash
uv run pytest                                   # all core tests
uv run pytest tests/test_scheduler.py           # one file
uv run pytest tests/test_config.py::test_rejects_zero   # one test
```

The UI modules are verified manually via the steps above; the automated tests cover the scheduling/session/validation/message core.
