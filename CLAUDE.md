# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project state

A `uv` Python project ("focus-timer"): a personal desktop app that reminds the user to stay focused on a named task at a recurring interval. Source code is still being built out — the current `main.py` is a placeholder shim and `timer.py` is empty; the design lives in `specs/001-focus-reminder/`.

## What it is (from the spec/plan)

- Single-user, local, no network/accounts/persistence (in-memory session state only).
- Delivery: **system-tray icon** (session running) + a **tkinter popup** each interval asking "Still focused?" with **Yes** / **Snooze**. Console fallback (`--no-gui`) for headless/SSH.
- Default interval 20 min; interval must be a positive number (reject 0/negative/non-numeric).

## Planned architecture

- Package `focus_timer/` with non-UI core (`config`, `session`, `scheduler`, `reminder`) kept **decoupled from and independently testable** without a display; UI lives in `focus_timer/ui/` (`popup`, `tray`, `start_dialog`, `console`) and is thin/swappable.
- Scheduler runs the timing loop on a worker thread using an interruptible `Event.wait` (instant stop, ~0 idle CPU); popups are marshalled onto tkinter's main thread.
- Full design artifacts: `specs/001-focus-reminder/{spec,plan,research,data-model,quickstart}.md` and `contracts/cli.md`.

## Stack

- Runtime deps: `pystray` + `Pillow` (tray). `tkinter` is stdlib (no install). Dev: `pytest`.

## Tooling

- Package/environment manager: **uv** (a `.venv/` and `.python-version` pinning 3.11 are present; `requires-python = ">=3.11"`).
- Add dependencies with `uv add <pkg>` (updates `pyproject.toml` and the lockfile) rather than editing `pyproject.toml` by hand or using bare `pip`.
- Run the app: `uv run python -m focus_timer` (or the shim `uv run python main.py`); options `--task "..."`, `--interval <min>`, `--no-gui`.
- Sync the environment after pulling dependency changes: `uv sync`.

## Testing

- `uv run pytest` — all tests; single file `uv run pytest tests/test_scheduler.py`; single test `uv run pytest tests/test_config.py::test_name`.
- Tests cover the non-UI core only; inject a fake clock into the scheduler for deterministic timing tests. UI modules are verified manually via `specs/001-focus-reminder/quickstart.md`.
