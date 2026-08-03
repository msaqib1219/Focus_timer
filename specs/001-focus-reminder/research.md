# Phase 0 Research: Focus Reminder App

**Feature**: 001-focus-reminder | **Date**: 2026-07-26

This document resolves the technical unknowns for the plan. The delivery style (small GUI popup + system tray) was confirmed by the user during planning.

## Decision 1: UI / delivery mechanism

- **Decision**: System-tray icon (`pystray`) for the running-session indicator + a `tkinter` popup window for each reminder, with **Yes** and **Snooze** buttons. A start dialog (`tkinter`) collects task + interval.
- **Rationale**: User explicitly chose the "small GUI popup with system tray" option. `tkinter` ships with standard CPython (no install, maximally portable for a showcase repo). `pystray` is the de-facto small cross-platform tray library and pairs with `Pillow` for the icon image.
- **Alternatives considered**:
  - *Console-only*: simplest and dependency-free, but rejected in favor of a more visible/polished showcase.
  - *Desktop notifications (`plyer`/`notify-send`)*: less interactive (no Snooze button), and delivery is less reliable across environments.
  - *PyQt/PySide*: far heavier dependency for a "simple side app"; overkill.

## Decision 2: Scheduling mechanism

- **Decision**: A dedicated scheduler running the timing loop off the main thread, invoking a callback each interval. Support **snooze** by rescheduling the next fire to a short delay. Use a `threading.Event`-based wait (not busy-loop) so stop is immediate and idle CPU is ~0.
- **Rationale**: `tkinter` owns the main thread's event loop; the scheduler must live on a worker thread and marshal popup creation back onto the UI thread (via `tk`'s `after`). `Event.wait(timeout)` gives precise, interruptible sleeps → meets "within 5 s of schedule" (SC-002) and instant stop (FR-003).
- **Alternatives considered**:
  - `time.sleep` loop: not cleanly interruptible; laggy stop.
  - `tkinter.after` only: workable but couples timing to the GUI, hurting headless testability of the core.
  - `sched`/`APScheduler`: APScheduler is an unnecessary dependency for one recurring interval.

## Decision 3: Interval validation & defaults

- **Decision**: Interval entered in minutes; must parse to a positive number. Reject `0`, negatives, and non-numeric input with a clear message; default to **20 minutes** when unspecified (per spec assumption). Store internally as seconds.
- **Rationale**: Directly satisfies FR-002 and FR-007. Minutes is the natural user unit; seconds internally simplifies scheduling and fake-clock tests.
- **Alternatives considered**: Accepting seconds directly (less user-friendly); silently clamping invalid values (violates FR-007's explicit-reject requirement).

## Decision 4: Message formatting

- **Decision**: `reminder.py` builds the prompt: if a task is set → `Are you still focused on "<task>"?`; otherwise a generic `Are you still focused on your task?`.
- **Rationale**: Satisfies FR-004/FR-005. Pure function → trivially unit-testable, no UI needed.

## Decision 5: Fallback when GUI/tray unavailable

- **Decision**: On startup, attempt to initialize tray + tkinter. If either fails (no display, no system tray, headless), fall back to `ui/console.py`, which prints reminders to the terminal (with an optional terminal bell). Log a one-line notice explaining the fallback.
- **Rationale**: Satisfies FR-008 (always-available text fallback) and keeps the app usable over SSH / minimal environments — important for a showcase repo others may run.
- **Alternatives considered**: Hard-failing without a display (poor UX, fails FR-008).

## Decision 6: Sleep/lock behavior

- **Decision**: Time-based only; if the machine sleeps, the interruptible wait simply resumes and the missed reminder is skipped (not queued into a burst) — consistent with spec Assumptions.
- **Rationale**: Matches documented assumption; avoids surprising bursts of popups on wake. Activity/idle detection is explicitly out of scope.

## Decision 7: Testing strategy

- **Decision**: Unit-test the non-UI core (`config`, `session`, `scheduler`, `reminder`) with `pytest`. Inject a fake clock / controllable wait into the scheduler so timing tests are deterministic and fast. UI modules (`popup`, `tray`, `start_dialog`) are thin and excluded from unit tests (manual/quickstart verification).
- **Rationale**: Keeps CI headless and fast; concentrates testing where the logic lives. Supports the plan's separation-of-concerns gate.

## Resolved Unknowns

| Unknown | Resolution |
|---------|------------|
| UI toolkit | `tkinter` (stdlib) + `pystray` + `Pillow` |
| How reminders scheduled | worker-thread `Event.wait` loop, UI-marshalled popup |
| Default interval | 20 minutes |
| Invalid interval handling | reject 0/negative/non-numeric, clear message |
| Headless / no-display behavior | console fallback (FR-008) |
| Persistence | none (in-memory, per spec) |

No `NEEDS CLARIFICATION` items remain.
