"""Scheduler tests driven by a fake wait (no real threads or sleeps)."""

from focus_timer.scheduler import Scheduler


class FakeClock:
    """Drives the scheduler loop a fixed number of times, then signals stop.

    Each call records the requested timeout and returns False (not stopped)
    until `fires` waits have elapsed, then returns True to end the loop.
    """

    def __init__(self, fires: int):
        self.remaining = fires
        self.timeouts: list[float] = []

    def __call__(self, timeout: float) -> bool:
        self.timeouts.append(timeout)
        if self.remaining <= 0:
            return True  # stop requested
        self.remaining -= 1
        return False


def test_fires_once_per_interval():
    calls = []
    clock = FakeClock(fires=3)
    sched = Scheduler(interval_seconds=1200, on_fire=lambda: calls.append(1), wait=clock)
    sched._run()  # run loop synchronously with the fake clock
    assert len(calls) == 3
    assert clock.timeouts[:3] == [1200, 1200, 1200]


def test_stop_halts_loop():
    calls = []
    clock = FakeClock(fires=0)  # immediately signals stop
    sched = Scheduler(interval_seconds=60, on_fire=lambda: calls.append(1), wait=clock)
    sched._run()
    assert calls == []


def test_snooze_shortens_next_wait():
    calls = []
    clock = FakeClock(fires=2)
    sched = Scheduler(interval_seconds=1200, on_fire=lambda: calls.append(1), wait=clock)
    sched.snooze(5)  # next wait should be 300s, then back to interval
    sched._run()
    assert clock.timeouts[0] == 300
    assert clock.timeouts[1] == 1200
