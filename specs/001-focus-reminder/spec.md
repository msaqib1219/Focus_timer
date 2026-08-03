# Feature Specification: Focus Reminder App

**Feature Branch**: `001-focus-reminder`
**Created**: 2026-07-26
**Status**: Draft
**Input**: User description: "i want to create a simple app which remind to focus on tasks while i am using this laptop. app must be built in python it will be my simple side app for self and showcasing on github"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Get periodic focus reminders (Priority: P1)

As someone working on my laptop, I want the app to nudge me at regular intervals to check whether I am still focused on my intended task, so that I catch myself when I drift into distractions and return to what matters.

**Why this priority**: This is the core reason the app exists. Without periodic nudges there is no product. It delivers value entirely on its own — a user can start it and immediately benefit.

**Independent Test**: Start the app with a chosen reminder interval, wait one interval, and confirm a visible/audible reminder appears without any further interaction.

**Acceptance Scenarios**:

1. **Given** the app is running with a 20-minute interval, **When** 20 minutes elapse, **Then** a focus reminder is presented to the user.
2. **Given** the app is running, **When** a reminder is presented, **Then** it clearly states a focus prompt (e.g., "Are you still focused on your task?") and does not require a response to keep running.
3. **Given** the app is running, **When** the user does nothing, **Then** reminders continue to repeat at the configured interval until the app is stopped.

---

### User Story 2 - Set the task I want to stay focused on (Priority: P2)

As a user starting a work session, I want to name the task or goal I intend to focus on, so that each reminder shows my own words and holds me accountable to a specific intention rather than a generic message.

**Why this priority**: Personalizing the reminder makes it meaningfully more effective, but the app still provides value with a generic prompt if this is absent.

**Independent Test**: Start a session, enter a task name, trigger a reminder, and confirm the reminder text includes the entered task.

**Acceptance Scenarios**:

1. **Given** the app is starting a session, **When** the user provides a task description, **Then** subsequent reminders reference that task.
2. **Given** no task was provided, **When** a reminder is presented, **Then** a sensible generic focus prompt is shown instead.

---

### User Story 3 - Configure and control the session (Priority: P3)

As a user, I want to set the reminder interval and start/stop the session easily, so that the app fits how I actually work instead of forcing a fixed rhythm.

**Why this priority**: Improves usability and adoption but the app can ship with a sensible default interval and manual stop (e.g., closing it) before this is polished.

**Independent Test**: Change the interval to a non-default value, confirm reminders honor the new value, then stop the session and confirm reminders cease.

**Acceptance Scenarios**:

1. **Given** the app is started, **When** the user sets an interval (e.g., 25 minutes), **Then** reminders occur at that interval.
2. **Given** an active session, **When** the user stops the session, **Then** no further reminders are presented.
3. **Given** an invalid interval is entered (e.g., zero, negative, or non-numeric), **When** the user submits it, **Then** the app rejects it and keeps or requests a valid value.

---

### Edge Cases

- What happens when the laptop is asleep or locked during a scheduled reminder? (Assumption: reminders are time-based while the app runs; a missed reminder due to sleep is delivered on next wake or simply skipped — see Assumptions.)
- What happens if the user starts a session but leaves the laptop idle for a long time? (Reminders continue on schedule; the app does not attempt to detect presence in the initial scope.)
- What happens when multiple instances of the app are started? (Assumption: out of scope; behavior is undefined and not guarded against initially.)
- What happens if the reminder mechanism is unavailable in the user's environment? (The app should still convey the reminder through an always-available fallback rather than failing silently.)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The app MUST present a focus reminder to the user automatically at a configurable, recurring time interval while a session is active.
- **FR-002**: The app MUST allow the user to specify the reminder interval, and MUST apply a sensible default interval if none is provided.
- **FR-003**: The app MUST allow the user to start a focus session and stop it, after which reminders cease.
- **FR-004**: The app MUST allow the user to optionally enter a task/goal, and MUST include that task in reminder messages when provided.
- **FR-005**: When no task is provided, the app MUST show a clear generic focus prompt.
- **FR-006**: Reminders MUST NOT block the user's work or require a mandatory response to continue; they are nudges, not interruptions that halt the app.
- **FR-007**: The app MUST reject invalid interval values (zero, negative, or non-numeric) and continue with a valid value.
- **FR-008**: The app MUST deliver reminders through a mechanism the user can perceive while working (visual and/or audible), with a text fallback that always works if the primary mechanism is unavailable.
- **FR-009**: The app MUST run continuously and repeat reminders until explicitly stopped by the user.

### Key Entities *(include if feature involves data)*

- **Focus Session**: A single running period of focus tracking. Attributes: reminder interval, optional task/goal description, active/stopped state, time the session started.
- **Reminder**: A single nudge presented to the user. Attributes: the message shown (task-specific or generic), the time it was presented.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A new user can start a focus session and receive their first correctly-timed reminder without reading documentation, in under 1 minute from launching the app.
- **SC-002**: Reminders fire within 5 seconds of the intended scheduled time under normal conditions.
- **SC-003**: 100% of reminders presented reflect the user's configured interval and, when set, their chosen task.
- **SC-004**: The app can run a continuous multi-hour session (e.g., 4+ hours) delivering reminders without the user needing to restart or reconfigure it.
- **SC-005**: A visitor viewing the project on a code-hosting site can understand what the app does and run it themselves by following the project's instructions, with no undocumented setup steps.

## Assumptions

- **Personal, single-user, local app**: It runs on the user's own laptop for the user's own use; no accounts, no multi-user support, no network/server component.
- **Delivery mechanism**: Reminders are delivered via desktop notifications where available, with a terminal/console text message as the always-available fallback. An audible cue is optional/nice-to-have.
- **Time-based, not activity-detecting**: The initial scope schedules reminders purely by elapsed time. The app does NOT monitor which application is in focus, screen content, keyboard/mouse activity, or otherwise detect actual distraction.
- **Default interval**: A 20-minute default interval is assumed if the user specifies none.
- **No persistence required initially**: Session settings and reminder history do not need to survive after the app is closed. (History/statistics are a possible future enhancement.)
- **Sleep/lock behavior**: If the laptop sleeps, missed reminders are simply skipped rather than queued and fired in a burst on wake.
- **Showcase-quality**: Because a goal is showcasing on a code-hosting site, the project is expected to include clear run instructions in its README, but the specific documentation content is out of scope for this feature spec.

## Out of Scope

- Detecting actual user activity, idle time, or which app/window is in focus.
- Blocking or restricting distracting applications or websites.
- Persistent history, streaks, productivity statistics, or reporting.
- Multi-user, syncing, cloud, or mobile support.
- Integrations with external task managers or calendars.
