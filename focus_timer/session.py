"""Focus session model."""

import time
from enum import Enum


class SessionState(Enum):
    ACTIVE = "active"
    STOPPED = "stopped"


class FocusSession:
    """One running period of focus tracking (in-memory only)."""

    def __init__(self, interval_seconds: int, task: str | None = None):
        self.interval_seconds = interval_seconds
        self.task = _normalize_task(task)
        self.state = SessionState.STOPPED
        self.started_at: float | None = None

    def start(self) -> None:
        self.state = SessionState.ACTIVE
        self.started_at = time.monotonic()

    def stop(self) -> None:
        self.state = SessionState.STOPPED

    @property
    def is_active(self) -> bool:
        return self.state == SessionState.ACTIVE


def _normalize_task(task: str | None) -> str | None:
    if task is None:
        return None
    stripped = task.strip()
    return stripped or None
