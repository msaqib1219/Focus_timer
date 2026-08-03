"""FocusSession state and task-normalization tests."""

from focus_timer.session import FocusSession, SessionState


def test_starts_stopped():
    s = FocusSession(interval_seconds=1200)
    assert s.state == SessionState.STOPPED
    assert not s.is_active
    assert s.started_at is None


def test_start_activates_and_records_time():
    s = FocusSession(interval_seconds=1200)
    s.start()
    assert s.state == SessionState.ACTIVE
    assert s.is_active
    assert s.started_at is not None


def test_stop_deactivates():
    s = FocusSession(interval_seconds=1200)
    s.start()
    s.stop()
    assert s.state == SessionState.STOPPED
    assert not s.is_active


def test_task_normalized():
    assert FocusSession(1200, task="  Write report  ").task == "Write report"
    assert FocusSession(1200, task="   ").task is None
    assert FocusSession(1200, task=None).task is None
