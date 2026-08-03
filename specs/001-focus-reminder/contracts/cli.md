# Contracts: Focus Reminder App

**Feature**: 001-focus-reminder | **Date**: 2026-07-26

This is a local desktop app, not a networked service, so there are no HTTP/REST endpoints. The "contracts" are the invocation surface and the internal component boundaries that the tasks and tests will hold to.

## Invocation contract

The app is launched as a module (or via the `main.py` shim):

```
python -m focus_timer [--task "<text>"] [--interval <minutes>] [--no-gui]
uv run python main.py [--task "<text>"] [--interval <minutes>] [--no-gui]
```

| Argument | Required | Default | Behavior |
|----------|----------|---------|----------|
| `--task` | No | none → generic prompt | Task/goal shown in each reminder (FR-004). |
| `--interval` | No | `20` (minutes) | Reminder interval; rejected if ≤0 or non-numeric (FR-002, FR-007). |
| `--no-gui` | No | off | Force the console fallback path (FR-008), useful headless/over SSH. |

Behavior:
- If `--task`/`--interval` are omitted, the GUI start dialog collects them.
- Invalid `--interval` → clear error message; exit non-zero (CLI path) or re-prompt (GUI path).
- No arguments + GUI available → tray icon + start dialog appears.

## Component contracts (internal, testable)

### `config.parse_interval(value) -> int`
- **Input**: user-supplied minutes (str or number).
- **Output**: `interval_seconds` (int > 0).
- **Raises**: `ValueError` with a clear message on `0`, negative, or non-numeric (FR-007).

### `reminder.build_message(task: str | None) -> str`
- Returns `Are you still focused on "<task>"?` when task is non-empty, else `GENERIC_PROMPT` (FR-004/FR-005). Pure function.

### `session.FocusSession`
- `start()` → sets state `ACTIVE`, records `started_at`.
- `stop()` → sets state `STOPPED`.
- Exposes `is_active` for the scheduler loop.

### `scheduler.Scheduler(interval_seconds, on_fire, sleep=...)`
- Runs a loop on a worker thread; calls `on_fire()` every `interval_seconds` while active.
- `snooze(minutes)` → next fire delayed by that amount; state unchanged.
- `stop()` → loop exits promptly (interruptible wait); no further `on_fire` (FR-003, FR-009).
- `sleep`/clock is injectable for deterministic tests (fake clock).

### UI layer (`ui/`)
- `popup.show(message, on_yes, on_snooze)` → non-modal reminder window (FR-006).
- `tray.run(menu)` → tray icon with Start/Stop/Quit.
- `console.show(message)` → prints reminder (+ optional bell) — the fallback (FR-008).

## Acceptance mapping

Each functional requirement maps to a component contract above and is verified by the corresponding `tests/test_*.py` (core) or the `quickstart.md` manual steps (UI).
