"""Exercise 4 (02_Claude) - Spot the bug in "AI-written" code.

Pretend an AI assistant wrote these three helpers for your installation. They look
fine, they have docstrings, they even run. But each one has ONE bug that would
bite you on opening night.

Your job (see ex04_spot_the_bug.md for the full steps):
  1. Run the tests and read the failures:
         uv run pytest modules/02_Claude/exercises/tests/test_spot_the_bug.py
  2. Find and fix each bug YOURSELF first (15 minutes, no AI).
  3. Then ask Claude to review this file - but tell it not to fix anything,
     only explain what it sees. Did it find the same bugs? Did it find others?
"""

from __future__ import annotations

from typing import List


def brightness_from_distance(distance_cm: float, near: float = 20.0, far: float = 200.0) -> int:
    """LED brightness for a distance sensor: 255 when someone is `near` (or closer),
    0 when they are `far` (or further away), smoothly in between.
    Always returns a whole number from 0 to 255, so it is safe to send to the Arduino.
    """
    t = (distance_cm - near) / (far - near)
    return int(255 * (1 - t))


def average_activity(readings: List[float]) -> float:
    """Average of the last motion readings, ignoring the very first one
    (the first frame of a camera is often black). Returns 0.0 if there is nothing to average.
    """
    usable = readings[1:]
    return sum(usable) / len(readings)


def seconds_to_frames(seconds: float, fps: int = 60) -> int:
    """How many frames a cue lasts in TouchDesigner (rounded to the nearest frame).

    >>> seconds_to_frames(1.5)
    90
    """
    return int(seconds) * fps
