# Tasks: Focus Reminder App

**Feature**: 001-focus-reminder | **Date**: 2026-07-26
**Input**: Design documents in `specs/001-focus-reminder/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli.md, quickstart.md

**Tests**: Included for the non-UI core only (per plan Testing strategy). UI modules are verified manually via quickstart.md.

## Path conventions

Single Python project at repo root. Package `focus_timer/` (with `ui/` subpackage), tests in `tests/`. All paths below are relative to the repo root.

---

## Phase 1: Setup

- [X] T001 Add runtime deps (`pystray`, `Pillow`) and dev dep (`pytest`) to `pyproject.toml` via `uv add pystray pillow` and `uv add --dev pytest`, then `uv sync`
- [X] T002 [P] Create package skeleton: `focus_timer/__init__.py`, `focus_timer/ui/__init__.py`, and empty `tests/__init__.py`
- [X] T003 [P] Configure pytest in `pyproject.toml` (`[tool.pytest.ini_options]` with `testpaths = ["tests"]`)

---

## Phase 2: Foundational (blocking prerequisites)

**Purpose**: Core primitives every user story depends on. No user story can complete until these exist.

- [X] T004 [P] Add configuration constants in `focus_timer/config.py`: `DEFAULT_INTERVAL_MINUTES = 20`, `SNOOZE_MINUTES = 5`, `GENERIC_PROMPT = 'Are you still focused on your task?'`
- [X] T005 [P] Define `SessionState` enum (`ACTIVE`, `STOPPED`) in `focus_timer/session.py`

**Checkpoint**: Constants and state enum importable — user story phases can begin.

---

## Phase 3: User Story 1 - Get periodic focus reminders (Priority: P1) 🎯 MVP

**Goal**: Running the app produces a recurring reminder at the configured interval until stopped.

**Independent Test**: Start the app with a short interval; confirm a reminder appears one interval later without further interaction, and repeats.

### Tests for User Story 1

- [X] T006 [P] [US1] Write `tests/test_scheduler.py`: with an injected fake clock, `Scheduler` calls `on_fire` once per `interval_seconds`, `stop()` halts further calls promptly, and the loop only runs while active
- [X] T007 [P] [US1] Write `tests/test_session.py`: `FocusSession.start()` → `ACTIVE` + records `started_at`; `stop()` → `STOPPED`; `is_active` reflects state

### Implementation for User Story 1

- [X] T008 [US1] Implement `FocusSession` in `focus_timer/session.py`: fields `task`, `interval_seconds`, `state`, `started_at`; methods `start()`, `stop()`, property `is_active` (depends on T005)
- [X] T009 [US1] Implement `Scheduler` in `focus_timer/scheduler.py`: worker-thread loop using an interruptible `threading.Event.wait(timeout)`; `__init__(interval_seconds, on_fire, sleep=...)`; `start()`, `stop()`; injectable clock/wait for tests (satisfies FR-001, FR-009, and SC-002 timing)
- [X] T010 [P] [US1] Implement generic reminder message in `focus_timer/reminder.py`: `build_message(task=None)` returns `GENERIC_PROMPT` when task empty (task-specific branch completed in US2)
- [X] T011 [P] [US1] Implement console output in `focus_timer/ui/console.py`: `show(message)` prints the reminder (with optional terminal bell)
- [X] T012 [US1] Implement app wiring in `focus_timer/app.py`: build a `FocusSession`, create a `Scheduler` whose `on_fire` formats a message via `reminder.build_message` and displays it, `run()` starts the session + scheduler and blocks until stopped (Ctrl+C → `stop()`)
- [X] T013 [US1] Implement entrypoint `focus_timer/__main__.py` and update root `main.py` to call `focus_timer.app.run()`, so `uv run python -m focus_timer` and `uv run python main.py` both launch a session with default interval

**Checkpoint**: `uv run python -m focus_timer --no-gui` (flag added in US3; here run with defaults) emits recurring console reminders and stops on Ctrl+C. MVP delivered.

---

## Phase 4: User Story 2 - Set the task to stay focused on (Priority: P2)

**Goal**: The user names a task; each reminder references it, else a generic prompt is shown.

**Independent Test**: Start a session with a task; confirm the reminder text includes it; start without one and confirm the generic prompt.

### Tests for User Story 2

- [X] T014 [P] [US2] Write `tests/test_reminder.py`: `build_message("Write report")` → `Are you still focused on "Write report"?`; `build_message(None)` and `build_message("  ")` → `GENERIC_PROMPT`

### Implementation for User Story 2

- [X] T015 [US2] Extend `focus_timer/reminder.py` `build_message(task)`: when task is non-empty (after strip) return `Are you still focused on "<task>"?` (FR-004); keep generic branch (FR-005)
- [X] T016 [US2] Normalize `task` in `FocusSession` (`focus_timer/session.py`): strip whitespace, treat empty as `None` (per data-model rules)
- [X] T017 [US2] Pass the session's `task` through `on_fire` in `focus_timer/app.py` so displayed reminders are task-specific

**Checkpoint**: Reminders reflect the user's task when provided; generic otherwise. US1 + US2 both work.

---

## Phase 5: User Story 3 - Configure and control the session (Priority: P3)

**Goal**: User sets interval, starts/stops the session, and invalid intervals are rejected. Adds the GUI (tray + popup + start dialog) with console fallback.

**Independent Test**: Set a non-default interval and confirm reminders honor it; stop and confirm they cease; enter an invalid interval and confirm rejection.

### Tests for User Story 3

- [X] T018 [P] [US3] Write `tests/test_config.py`: `parse_interval("25")` → 1500; `parse_interval` raises `ValueError` with a clear message for `"0"`, `"-5"`, and `"abc"` (FR-007)

### Implementation for User Story 3

- [X] T019 [US3] Implement `parse_interval(value) -> int` in `focus_timer/config.py`: parse minutes, reject 0/negative/non-numeric with `ValueError`, return seconds (FR-002, FR-007)
- [X] T020 [US3] Add argument parsing in `focus_timer/__main__.py`: `--task`, `--interval` (via `parse_interval`, default 20), `--no-gui`; invalid interval → clear error + non-zero exit (contracts/cli.md)
- [X] T021 [P] [US3] Implement reminder popup in `focus_timer/ui/popup.py`: non-modal `tkinter` window showing the message with **Yes** and **Snooze** buttons and callbacks `on_yes`/`on_snooze` (FR-006)
- [X] T022 [P] [US3] Implement start dialog in `focus_timer/ui/start_dialog.py`: `tkinter` dialog collecting task + interval (used when flags omitted), reusing `parse_interval` for validation
- [X] T023 [P] [US3] Implement system tray in `focus_timer/ui/tray.py`: `pystray` icon (image via `Pillow`) with Start/Stop/Quit menu wired to session control
- [X] T024 [US3] Add `snooze(minutes)` to `Scheduler` (`focus_timer/scheduler.py`): delay next fire by `SNOOZE_MINUTES` without changing session state (data-model state transitions)
- [X] T025 [US3] Integrate GUI in `focus_timer/app.py`: on start, attempt tray + tkinter init; run tray with popups marshalled onto tkinter's main thread; wire popup **Snooze** → `Scheduler.snooze`; **Stop/Quit** → `session.stop()` + scheduler stop (FR-003)
- [X] T026 [US3] Implement GUI→console fallback in `focus_timer/app.py`: if tray/tkinter init fails or `--no-gui` is set, use `ui/console.py` and log a one-line notice (FR-008)

**Checkpoint**: All three user stories functional — configurable interval, GUI popups with Snooze, tray control, start/stop, invalid-interval rejection, headless fallback.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T027 [P] Write `README.md` with what-it-does + run instructions mirroring `quickstart.md` (SC-005 showcase readiness)
- [X] T028 [P] Remove obsolete placeholder `timer.py` (superseded by the `focus_timer/` package)
- [X] T029 [P] Add module docstrings and a one-line usage note to `focus_timer/__main__.py`
- [X] T030 Run `uv run pytest` and manually walk `quickstart.md` Verify steps 1–8 (all FRs); confirm a multi-hour run stays stable (SC-004)

---

## Dependencies & Execution Order

- **Setup (Phase 1)** → blocks everything.
- **Foundational (Phase 2)** → blocks all user stories (constants + `SessionState`).
- **User Story 1 (Phase 3)** → MVP; depends only on Setup + Foundational.
- **User Story 2 (Phase 4)** → depends on Foundational + US1's `reminder.py`/`app.py` (extends them).
- **User Story 3 (Phase 5)** → depends on Foundational + US1 (`app.py`, `scheduler.py`); independent of US2.
- **Polish (Phase 6)** → after desired stories complete.

Story completion order: US1 → US2 → US3 (priority order). US2 and US3 are independent of each other and could be swapped or parallelized by separate developers after US1.

## Parallel Execution Examples

- **Setup**: T002 and T003 run in parallel after T001.
- **Foundational**: T004 and T005 run in parallel (different files).
- **US1 tests**: T006 and T007 in parallel; then T010 and T011 in parallel (different files) alongside T008/T009.
- **US3 UI**: T021, T022, T023 in parallel (separate `ui/` files) before integration T025.
- **Polish**: T027, T028, T029 in parallel.

## Implementation Strategy

- **MVP = Phase 1 + Phase 2 + Phase 3 (US1)**: a runnable app that emits recurring console reminders and stops on Ctrl+C.
- **Incremental**: add US2 (personalized message), then US3 (GUI + config + control). Each phase is independently testable at its checkpoint.
