---
id: 0003
title: Focus Reminder Tasks
stage: tasks
feature: 001-focus-reminder
date: 2026-07-26
branch: 001-focus-reminder
surface: cli
model: claude-opus-4-8
status: complete
---

## Prompt

/sp.tasks

## Response

Generated `specs/001-focus-reminder/tasks.md` from the plan artifacts (agent-native; `.specify/` tooling absent).

30 tasks across 6 phases, organized by user story:
- Phase 1 Setup (T001–T003): deps, package skeleton, pytest config.
- Phase 2 Foundational (T004–T005): config constants, `SessionState` enum.
- Phase 3 US1 / P1 MVP (T006–T013): scheduler + session + generic reminder + console output + app wiring + entrypoint.
- Phase 4 US2 / P2 (T014–T017): task-specific message formatting.
- Phase 5 US3 / P3 (T018–T026): interval validation, CLI args, tkinter popup/start dialog, pystray tray, snooze, GUI integration + console fallback.
- Phase 6 Polish (T027–T030): README, remove placeholder `timer.py`, docstrings, full verify run.

Tests included for the non-UI core only (test_scheduler, test_session, test_reminder, test_config) per the plan's testing strategy; UI verified via quickstart.

All tasks follow the strict checklist format (checkbox, ID, [P]/[US] labels, file paths). MVP = Phases 1–3 (US1). US2 and US3 are independent of each other after US1.

Next step: `/sp.implement` (or `/sp.analyze` for a consistency check first).
