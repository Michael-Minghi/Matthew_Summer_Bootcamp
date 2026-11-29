"""Tests for exercise 1. Run: uv run pytest modules/01_Python/exercises/tests/test_ex01_facade_grid.py

You don't need to edit this file. Each test checks one thing your code should do;
the name says what. A failing test prints what it expected and what it got.
"""

import pytest

from ex01_facade_grid import checkerboard, glass_area, grid_points, panel_count


def test_panel_count():
    assert panel_count(4, 3) == 12
    assert panel_count(1, 1) == 1
    assert panel_count(0, 5) == 0


def test_grid_points_order_and_values():
    assert grid_points(2, 2, 1.5, 3.0) == [(0.0, 0.0), (1.5, 0.0), (0.0, 3.0), (1.5, 3.0)]


def test_grid_points_length():
    assert len(grid_points(6, 4, 1.5, 3.0)) == 24


def test_glass_area():
    assert glass_area(4, 3, 1.5, 3.0) == pytest.approx(48.72)
    assert glass_area(1, 1, 1.0, 1.0, frame=0.0) == pytest.approx(1.0)


def test_checkerboard_small():
    assert checkerboard(3, 2) == [[True, False, True], [False, True, False]]


def test_checkerboard_shape():
    pattern = checkerboard(5, 4)
    assert len(pattern) == 4
    assert all(len(row) == 5 for row in pattern)
