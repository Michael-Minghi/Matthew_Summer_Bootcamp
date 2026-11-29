"""Tests for exercise 2. Run: uv run pytest modules/01_Python/exercises/tests/test_ex02_stairs.py"""

import pytest

from ex02_stairs import blondel, design_stair, is_comfortable, risers_needed


def test_blondel():
    assert blondel(0.17, 0.29) == pytest.approx(0.63)


def test_is_comfortable():
    assert is_comfortable(0.17, 0.29) is True
    assert is_comfortable(0.22, 0.30) is False   # 0.74: too steep and long
    assert is_comfortable(0.15, 0.30) is True    # exactly 0.60 counts


def test_risers_needed_rounds_up():
    assert risers_needed(3.0) == 17


def test_risers_needed_exact_division():
    # The floating-point trap: 2.7 / 0.18 is 15.000000000000002 in Python.
    assert risers_needed(2.7) == 15
    assert risers_needed(3.24) == 18
    assert risers_needed(3.6) == 20


def test_risers_needed_custom_max():
    assert risers_needed(3.0, max_riser=0.15) == 20


def test_design_stair_numbers():
    s = design_stair(3.0)
    assert s["risers"] == 17
    assert s["riser"] == pytest.approx(3.0 / 17)
    assert s["going"] == pytest.approx(0.63 - 2 * 3.0 / 17)
    assert s["treads"] == 16
    assert s["run"] == pytest.approx(16 * s["going"])
    assert s["comfortable"] is True
