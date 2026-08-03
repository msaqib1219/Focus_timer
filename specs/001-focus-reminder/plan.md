# Implementation Plan: Focus Reminder App

**Branch**: `001-focus-reminder` | **Date**: 2026-07-26 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/001-focus-reminder/spec.md`

## Summary

A simple, single-user desktop app that periodically reminds the user to stay focused on a named task while working on their laptop. The app runs as a small GUI: a system-tray icon indicates an active session, and at each configured interval a lightweight popup window asks "Still focused?" referencing the user's task, with **Yes** and **Snooze** actions. Built in Python, prioritizing a small dependency footprint and easy "clone and run" showcasing on a code-hosting site.

## Technical Context

**Language/Version**: Python 3.11 (pinned via `.python-version`, `requires-python = ">=3.11"`)
**Primary Dependencies**:
- `tkinter` (standard library) — popup reminder window and session start dialog. No install needed on standard CPython.
- `pystray` — cross-platform system-tray icon.
- `Pillow` — tray icon image generation (required by `pystray`).
**Storage**: None. Session state is in-memory only (per spec Assumptions — no persistence in initial scope).
**Testing**: `pytest` (dev dependency) for the non-GUI core (scheduling logic, session model, interval validation, message formatting).
**Target Platform**: Desktop (Linux/Windows/macOS). Primary/dev target is Linux (repo host). Tray behavior on Linux depends on a system-tray/AppIndicator being present.
**Project Type**: Single project (one Python package + entrypoint).
**Performance Goals**: Reminder fires within 5 s of the scheduled time (SC-002); negligible idle CPU/memory between reminders.
**Constraints**: Reminders must not block the user's work (non-modal, dismissable, no forced response — FR-006). Must run continuously for 4+ hours (SC-004). Text/console fallback path must exist if the GUI/tray cannot initialize (FR-008).
**Scale/Scope**: Single local user, one active session at a time.

## Constitution Check

No project constitution exists (`.specify/memory/constitution.md` is absent), so there are no ratified gates to evaluate. Applying sensible defaults instead:

- **Simplicity**: PASS — single package, standard-library GUI (`tkinter`), only two small third-party deps (`pystray`, `Pillow`), no service/DB/network.
- **Separation of concerns**: PASS — scheduling/session logic is decoupled from GUI so the core is unit-testable without a display.
- **Showcase clarity**: PASS — plan includes a `quickstart.md` and README run instructions (SC-005).

*Re-evaluated post-design: still PASS. No new complexity introduced; the tray dependency is isolated behind a fallback so the core remains testable headlessly.*

## Project Structure

### Documentation (this feature)

```
specs/001-focus-reminder/
├── spec.md
├── plan.md              # this file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/
│   └── cli.md           # invocation + internal component contracts
└── checklists/
    └── requirements.md
```

### Source Code (repository root)

```
focus_timer/
├── __init__.py
├── __main__.py          # `python -m focus_timer` entrypoint → app.run()
├── session.py           # FocusSession model: interval, task, state, start time
├── scheduler.py         # recurring timer loop; fires callback each interval; snooze support
├── reminder.py          # message formatting (task-specific vs generic prompt)
├── config.py            # defaults + interval validation (reject 0/negative/non-numeric)
├── ui/
│   ├── __init__.py
│   ├── popup.py         # tkinter "Still focused?" popup with Yes/Snooze
│   ├── tray.py          # pystray system-tray icon + menu (Start/Stop/Quit)
│   ├── start_dialog.py  # tkinter dialog to enter task + interval
│   └── console.py       # text fallback when GUI/tray unavailable
└── app.py               # wires session + scheduler + ui together

tests/
├── test_config.py       # interval validation
├── test_session.py      # session state transitions
├── test_scheduler.py    # fires on schedule, stop halts, snooze delays (fake clock)
└── test_reminder.py     # task-specific vs generic message formatting

main.py                  # thin shim → focus_timer.__main__ (kept for `uv run python main.py`)
```

**Structure Decision**: Single Python package `focus_timer/` with a `ui/` subpackage isolating all display code. The non-UI modules (`session`, `scheduler`, `reminder`, `config`) carry all logic and are the unit-tested surface; the `ui/` layer is thin and swappable (popup ↔ console fallback). This keeps the app testable in a headless CI environment despite being a GUI app.

## Complexity Tracking

No constitution gate violations to justify. The only notable complexity is the optional system-tray dependency; it is contained in `ui/tray.py` and degrades to `ui/console.py` when unavailable, so it adds no risk to the core.

## Phase 0: Research

See [research.md](./research.md). All Technical Context items are resolved — no remaining NEEDS CLARIFICATION.

## Phase 1: Design & Contracts

- Entities and validation rules: [data-model.md](./data-model.md)
- Invocation and component contracts: [contracts/cli.md](./contracts/cli.md)
- Run instructions: [quickstart.md](./quickstart.md)
- Agent context (`CLAUDE.md`) updated with the chosen stack.

## Phase 2: Next Step

Run `/sp.tasks` to generate a dependency-ordered `tasks.md` from these artifacts.
