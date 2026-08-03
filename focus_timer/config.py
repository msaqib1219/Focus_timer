"""Configuration constants and interval validation."""

DEFAULT_INTERVAL_MINUTES = 20
SNOOZE_MINUTES = 5
GENERIC_PROMPT = "Are you still focused on your task?"


def parse_interval(value) -> int:
    """Parse a user-supplied interval in minutes into seconds.

    Rejects zero, negative, and non-numeric input with a clear ValueError.
    """
    try:
        minutes = float(value)
    except (TypeError, ValueError):
        raise ValueError(
            f"Interval must be a number of minutes, got {value!r}."
        )
    if minutes <= 0:
        raise ValueError(
            f"Interval must be greater than 0 minutes, got {minutes}."
        )
    return int(round(minutes * 60))
