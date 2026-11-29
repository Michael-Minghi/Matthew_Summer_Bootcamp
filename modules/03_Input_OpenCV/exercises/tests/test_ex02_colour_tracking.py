"""Tests for exercise 2. Run: uv run pytest modules/03_Input_OpenCV/exercises/tests/test_ex02_colour_tracking.py

These tests draw simple pictures with numpy (no camera needed) and check your functions.
"""

import numpy as np
import pytest

from ex02_colour_tracking import LOWER, UPPER, largest_blob_centre, make_mask

GREEN_BGR = (40, 200, 40)


def picture_with_square(x0, y0, size, colour=GREEN_BGR, shape=(240, 320)):
    image = np.zeros((shape[0], shape[1], 3), dtype=np.uint8)
    image[y0:y0 + size, x0:x0 + size] = colour
    return image


def test_mask_is_white_only_on_the_green_square():
    mask = make_mask(picture_with_square(100, 50, 40), LOWER, UPPER)
    assert mask.shape == (240, 320)
    assert mask.dtype == np.uint8
    assert mask[70, 120] == 255      # inside the square
    assert mask[10, 10] == 0         # black background
    assert np.count_nonzero(mask) == 40 * 40


def test_mask_ignores_red():
    mask = make_mask(picture_with_square(100, 50, 40, colour=(0, 0, 255)), LOWER, UPPER)
    assert np.count_nonzero(mask) == 0


def test_centre_of_a_square():
    mask = np.zeros((240, 320), dtype=np.uint8)
    mask[50:90, 100:140] = 255            # 40 x 40 square, centre at (119.5, 69.5)
    x, y = largest_blob_centre(mask)
    assert x == pytest.approx(119.5, abs=1.0)
    assert y == pytest.approx(69.5, abs=1.0)


def test_picks_the_biggest_shape():
    mask = np.zeros((240, 320), dtype=np.uint8)
    mask[10:20, 10:20] = 255              # small
    mask[100:200, 200:300] = 255          # big, centre near (249.5, 149.5)
    x, y = largest_blob_centre(mask)
    assert x == pytest.approx(249.5, abs=1.0)
    assert y == pytest.approx(149.5, abs=1.0)


def test_returns_none_for_empty_or_tiny():
    empty = np.zeros((240, 320), dtype=np.uint8)
    assert largest_blob_centre(empty) is None
    tiny = empty.copy()
    tiny[5:8, 5:8] = 255                  # 9 pixels, below min_area=100
    assert largest_blob_centre(tiny) is None
