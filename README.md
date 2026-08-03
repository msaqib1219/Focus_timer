# Focus Timer

A small desktop app that nudges you to stay focused. You name what you're working
on, pick an interval, and every interval a popup asks **"Are you still focused on
\<your task\>?"** with **Yes** and **Snooze**. A system-tray icon shows the session
is running and lets you quit.

Runs entirely locally — no accounts, no network, no data stored.

## Install

Requires Python 3.11+ and [`uv`](https://docs.astral.sh/uv/).

```bash
uv sync
```

## Run

Full GUI (tray icon + popup reminders). With no options it opens a small start
dialog to collect the task and interval:

```bash
uv run python -m focus_timer
```

Skip the dialog by passing options:

```bash
uv run python -m focus_timer --task "Write the report" --interval 25
```

Console mode, for headless machines or over SSH:

```bash
uv run python -m focus_timer --task "Deep work" --interval 20 --no-gui
```

Stop from the tray menu (**Stop / Quit**), or press `Ctrl+C` in console mode.

### Options

| Option | Default | Description |
| --- | --- | --- |
| `--task "..."` | none (generic prompt) | What you want to stay focused on |
| `--interval <minutes>` | `20` | Reminder interval; must be greater than 0 |
| `--no-gui` | off | Print reminders to the terminal instead of showing popups |

Snoozing delays the next reminder by 5 minutes instead of a full interval. If the
GUI can't start (no display, no system tray), the app prints a notice and falls
back to console mode automatically.

## How it works

- `focus_timer/config.py` — defaults and interval validation
- `focus_timer/session.py` — session state (task, interval, active/stopped)
- `focus_timer/scheduler.py` — worker-thread loop on an interruptible
  `Event.wait`, so stopping is instant and idling costs no CPU
- `focus_timer/reminder.py` — reminder message text
- `focus_timer/app.py` — wires the above to a UI
- `focus_timer/ui/` — `popup`, `tray`, `start_dialog`, `console`

The core is deliberately free of UI imports so it can be tested without a display.

## Tests

```bash
uv run pytest
```

The tests cover the scheduling, session, validation, and message core (the
scheduler takes an injected clock for deterministic timing tests). The UI is
verified manually via `specs/001-focus-reminder/quickstart.md`.
