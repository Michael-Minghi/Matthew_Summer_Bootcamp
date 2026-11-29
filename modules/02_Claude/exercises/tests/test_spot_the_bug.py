"""Tests for 02_Claude exercise 4. They describe what the code SHOULD do.
Run: uv run pytest modules/02_Claude/exercises/tests/test_spot_the_bug.py
"""

import pytest

from spot_the_bug import average_activity, brightness_from_distance, seconds_to_frames


def test_brightness_in_the_middle():
    assert brightness_from_distance(110) == 127


def test_brightness_is_always_a_safe_value():
    assert brightness_from_distance(5) == 255       # closer than `near`
    assert brightness_from_distance(500) == 0       # further than `far`
    assert brightness_from_distance(-1) == 255      # sensors sometimes send -1


def test_average_ignores_first_reading():
    assert average_activity([0.0, 0.2, 0.4]) == pytest.approx(0.3)


def test_average_of_too_few_readings():
    assert average_activity([]) == 0.0
    assert average_activity([0.5]) == 0.0


def test_seconds_to_frames():
    assert seconds_to_frames(1.5) == 90
    assert seconds_to_frames(2) == 120
    assert seconds_to_frames(0.25, fps=30) == 8     # 7.5 rounds to 8
