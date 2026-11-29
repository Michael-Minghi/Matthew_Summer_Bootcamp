"""Tests for exercise 3. Run: uv run pytest modules/03_Input_OpenCV/exercises/tests/test_ex03_motion_detection.py"""

import numpy as np
import pytest

from ex03_motion_detection import activity_level, motion_mask, to_gray_blur


def test_to_gray_blur_shape_and_type():
    frame = np.full((120, 160, 3), 100, dtype=np.uint8)
    gray = to_gray_blur(frame)
    assert gray.shape == (120, 160)
    assert gray.dtype == np.uint8


def test_no_motion_between_identical_frames():
    gray = np.full((100, 100), 80, dtype=np.uint8)
    mask = motion_mask(gray, gray.copy())
    assert np.count_nonzero(mask) == 0
    assert activity_level(mask) == 0.0


def test_a_moved_square_shows_up():
    before = np.zeros((100, 100), dtype=np.uint8)
    after = before.copy()
    after[0:50, 0:50] = 200                    # a quarter of the picture changed
    mask = motion_mask(before, after)
    assert mask[10, 10] == 255
    assert mask[90, 90] == 0
    assert activity_level(mask) == pytest.approx(0.25)


def test_small_changes_are_ignored():
    before = np.full((100, 100), 100, dtype=np.uint8)
    after = before + 10                        # change of 10 < threshold 25
    assert activity_level(motion_mask(before, after)) == 0.0
