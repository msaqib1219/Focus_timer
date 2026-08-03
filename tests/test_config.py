"""Interval validation tests."""

import pytest

from focus_timer.config import parse_interval


def test_parses_minutes_to_seconds():
    assert parse_interval("25") == 1500
    assert parse_interval(20) == 1200
    assert parse_interval("0.5") == 30


def test_rejects_zero():
    with pytest.raises(ValueError):
        parse_interval("0")


def test_rejects_negative():
    with pytest.raises(ValueError):
        parse_interval("-5")


def test_rejects_non_numeric():
    with pytest.raises(ValueError):
        parse_interval("abc")
