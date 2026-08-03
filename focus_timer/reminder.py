"""Reminder message formatting."""

from focus_timer.config import GENERIC_PROMPT


def build_message(task: str | None = None) -> str:
    """Return a task-specific prompt when a task is set, else the generic prompt."""
    if task and task.strip():
        return f'Are you still focused on "{task.strip()}"?'
    return GENERIC_PROMPT
