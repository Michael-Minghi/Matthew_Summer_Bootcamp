"""Tests for exercise 6. Run: uv run pytest modules/01_Python/exercises/tests/test_ex06_compas_geometry.py"""

import math

import pytest

pytest.importorskip("compas", reason="COMPAS is not installed - run `uv sync`")

from compas.geometry import Polyline  # noqa: E402

from ex06_compas_geometry import fold_profile, rib_polylines, total_length  # noqa: E402


def coords(point):
    return (round(point.x, 6), round(point.y, 6), round(point.z, 6))


def test_fold_profile_points():
    profile = fold_profile(6, 3, 1)
    assert isinstance(profile, Polyline)
    assert [coords(p) for p in profile.points] == [
        (0, 0, 0), (1, 0, 1), (2, 0, 0), (3, 0, 1), (4, 0, 0), (5, 0, 1), (6, 0, 0)]


def test_fold_profile_length():
    assert fold_profile(6, 3, 1).length == pytest.approx(6 * math.sqrt(2))


def test_rib_count_and_spacing():
    ribs = rib_polylines(6, 3, 1, depth=3, count=4)
    assert len(ribs) == 4
    assert [round(r.points[0].y, 6) for r in ribs] == [0, 1, 2, 3]
    assert all(isinstance(r, Polyline) for r in ribs)


def test_single_rib():
    ribs = rib_polylines(6, 3, 1, depth=3, count=1)
    assert len(ribs) == 1
    assert coords(ribs[0].points[0]) == (0, 0, 0)


def test_ribs_keep_their_shape():
    ribs = rib_polylines(6, 3, 1, depth=3, count=4)
    assert all(r.length == pytest.approx(6 * math.sqrt(2)) for r in ribs)


def test_total_length():
    ribs = rib_polylines(6, 3, 1, depth=3, count=4)
    assert total_length(ribs) == pytest.approx(4 * 6 * math.sqrt(2))
