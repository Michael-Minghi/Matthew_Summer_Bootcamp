"""Repo-health tests for the 03_Input_OpenCV demos (no camera needed). Run: uv run pytest"""

import numpy as np
import pytest

from bootcamp.camera import TestPattern
from bootcamp.hands import Hand
from hands_to_osc import pinch_amount
from presence_to_osc import clean_mask, find_presence, new_subtractor


def test_find_presence_on_a_drawn_mask():
    mask = np.zeros((100, 200), dtype=np.uint8)
    mask[0:50, 100:200] = 255                       # top-right quarter
    result = find_presence(mask)
    assert result["amount"] == pytest.approx(0.25)
    assert result["x"] == pytest.approx(0.75, abs=0.01)
    assert result["y"] == pytest.approx(0.75, abs=0.02)   # y points up


def test_find_presence_empty_room():
    result = find_presence(np.zeros((100, 200), dtype=np.uint8))
    assert result == {"amount": 0.0, "x": None, "y": None}


def test_background_subtraction_finds_the_test_pattern_ball():
    source = TestPattern(width=320, height=240, fps=30, realtime=False)
    subtractor = new_subtractor()
    found = []
    for i in range(80):
        _, frame = source.read()
        rate = 0.05 if i < 60 else -1
        presence = find_presence(clean_mask(subtractor.apply(frame, learningRate=rate)))
        found.append(presence["x"] is not None)
    assert any(found[60:]), "the moving ball should be detected after warm-up"


def fake_hand(gap_px: float) -> Hand:
    """A hand whose palm is 100 px and whose thumb-index gap is `gap_px` (image 1000 x 1000)."""
    points = [(0.5, 0.5, 0.0)] * 21
    points[0] = (0.5, 0.6, 0.0)                     # wrist
    points[9] = (0.5, 0.5, 0.0)                     # middle knuckle: 100 px above the wrist
    points[4] = (0.4, 0.4, 0.0)                     # thumb tip
    points[8] = (0.4 + gap_px / 1000, 0.4, 0.0)     # index tip
    return Hand(points, "Right", 0.9)


def test_demo_pinch_amount():
    assert pinch_amount(fake_hand(5), 1000, 1000) == pytest.approx(1.0)
    assert pinch_amount(fake_hand(120), 1000, 1000) == pytest.approx(0.0)
    assert 0.0 < pinch_amount(fake_hand(50), 1000, 1000) < 1.0
