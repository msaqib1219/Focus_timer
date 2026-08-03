"""Reminder message formatting tests."""

from focus_timer.config import GENERIC_PROMPT
from focus_timer.reminder import build_message


def test_task_specific_message():
    assert build_message("Write report") == 'Are you still focused on "Write report"?'


def test_task_stripped():
    assert build_message("  Write report  ") == 'Are you still focused on "Write report"?'


def test_generic_when_no_task():
    assert build_message(None) == GENERIC_PROMPT
    assert build_message("") == GENERIC_PROMPT
    assert build_message("   ") == GENERIC_PROMPT
