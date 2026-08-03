# Phase 1 Data Model: Focus Reminder App

**Feature**: 001-focus-reminder | **Date**: 2026-07-26

All state is in-memory (no persistence). Entities below map to plain Python classes/dataclasses.

## Entity: FocusSession

Represents one running period of focus tracking.

| Field | Type | Rules / Notes |
|-------|------|---------------|
| `task` | `str \| None` | Optional user-entered goal. `None`/empty → generic prompt used (FR-005). Trimmed of whitespace. |
| `interval_seconds` | `int` | Reminder interval. MUST be > 0 (FR-002, FR-007). Derived from user minutes input. |
| `state` | `SessionState` | One of `ACTIVE`, `STOPPED`. Starts `ACTIVE` on start. |
| `started_at` | `float` | Monotonic/epoch timestamp when the session started. |

**Validation rules**:
- `interval_seconds` derived from minutes: reject `0`, negative, or non-numeric input before construction (see Config).
- `task`: if provided, stripped; if empty after strip → treated as `None`.

**State transitions**:
```
(new) --start--> ACTIVE --stop--> STOPPED
                   ^  |
                   |  | (snooze reschedules next reminder; state stays ACTIVE)
                   +--+
```
- `ACTIVE → STOPPED`: user stops session (tray "Stop"/"Quit" or Ctrl+C). No further reminders (FR-003, FR-009).
- Snooze does not change `state`; it only delays the next reminder fire.

## Entity: Reminder

A single nudge presented to the user.

| Field | Type | Rules / Notes |
|-------|------|---------------|
| `message` | `str` | Task-specific (`Are you still focused on "<task>"?`) or generic (`Are you still focused on your task?`). |
| `presented_at` | `float` | Timestamp the reminder was shown. |

- `Reminder` is transient (not stored beyond display in the initial scope). Message is produced by the pure formatter in `reminder.py` from the session's `task`.

## Entity: SessionState (enum)

| Value | Meaning |
|-------|---------|
| `ACTIVE` | Session running; scheduler firing reminders at the interval. |
| `STOPPED` | Session ended; scheduler halted; no reminders. |

## Configuration constants (config.py)

| Name | Value | Source |
|------|-------|--------|
| `DEFAULT_INTERVAL_MINUTES` | `20` | Spec assumption / FR-002 |
| `SNOOZE_MINUTES` | `5` | Reasonable default for the Snooze action |
| `GENERIC_PROMPT` | `Are you still focused on your task?` | FR-005 |

## Requirement → entity mapping

| Requirement | Covered by |
|-------------|-----------|
| FR-001 recurring reminder | `FocusSession.interval_seconds` + scheduler |
| FR-002 configurable interval + default | `interval_seconds`, `DEFAULT_INTERVAL_MINUTES` |
| FR-003 start/stop | `state` transitions |
| FR-004 task in message | `FocusSession.task` → `Reminder.message` |
| FR-005 generic prompt | `GENERIC_PROMPT` |
| FR-006 non-blocking nudge | `Reminder` shown non-modally (UI) |
| FR-007 reject invalid interval | validation before `FocusSession` construction |
| FR-008 perceivable + fallback | UI layer (popup ↔ console) |
| FR-009 repeat until stopped | scheduler loop while `state == ACTIVE` |
