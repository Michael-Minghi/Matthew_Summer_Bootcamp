"""Tests for exercise 5. Run: uv run pytest modules/03_Input_OpenCV/exercises/tests/test_ex05_hand_pinch.py

No camera or hand needed: the tests use made-up landmark positions.
"""

import pytest

from ex05_hand_pinch import distance, pinch_amount, update_switch

WRIST, MIDDLE_MCP = (0.0, 0.0), (0.0, 100.0)     # palm size 100


def test_distance():
    assert distance((0, 0), (3, 4)) == pytest.approx(5.0)
    assert distance((1, 1), (1, 1)) == 0


def test_pinch_touching_is_one():
    assert pinch_amount((50, 150), (55, 150), WRIST, MIDDLE_MCP) == pytest.approx(1.0)


def test_pinch_wide_open_is_zero():
    assert pinch_amount((0, 150), (100, 150), WRIST, MIDDLE_MCP) == pytest.approx(0.0)


def test_pinch_halfway():
    # gap 52.5 / palm 100 = 0.525, halfway between 0.15 and 0.9
    assert pinch_amount((0, 150), (52.5, 150), WRIST, MIDDLE_MCP) == pytest.approx(0.5)


def test_pinch_does_not_depend_on_hand_size():
    near = pinch_amount((0, 300), (105, 300), (0, 0), (0, 200))   # everything twice as big
    far = pinch_amount((0, 150), (52.5, 150), WRIST, MIDDLE_MCP)
    assert near == pytest.approx(far)


def test_pinch_with_zero_palm_is_safe():
    assert pinch_amount((0, 0), (1, 1), (5, 5), (5, 5)) == 0.0


def test_switch_hysteresis():
    assert update_switch(False, 0.7) is False    # not high enough to turn on
    assert update_switch(False, 0.85) is True    # turns on
    assert update_switch(True, 0.7) is True      # stays on in the middle band
    assert update_switch(True, 0.55) is False    # turns off
