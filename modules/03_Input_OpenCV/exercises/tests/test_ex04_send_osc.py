"""Tests for exercise 4. Run: uv run pytest modules/03_Input_OpenCV/exercises/tests/test_ex04_send_osc.py"""

import pytest

from ex04_send_osc import make_messages


def test_messages_with_a_centre():
    messages = make_messages((320, 120), 640, 480, 0.1)
    assert messages["/activity"] == pytest.approx(0.1)
    assert messages["/prop_found"] == 1
    assert messages["/prop_x"] == pytest.approx(0.5)
    assert messages["/prop_y"] == pytest.approx(0.75)    # 120 px from the top = high up


def test_corners():
    top_left = make_messages((0, 0), 640, 480, 0.0)
    assert top_left["/prop_x"] == pytest.approx(0.0)
    assert top_left["/prop_y"] == pytest.approx(1.0)
    bottom_right = make_messages((640, 480), 640, 480, 0.0)
    assert bottom_right["/prop_x"] == pytest.approx(1.0)
    assert bottom_right["/prop_y"] == pytest.approx(0.0)


def test_no_centre_means_not_found_and_no_position():
    messages = make_messages(None, 640, 480, 0.3)
    assert messages == {"/activity": 0.3, "/prop_found": 0}


def test_all_addresses_start_with_a_slash():
    assert all(address.startswith("/") for address in make_messages((1, 1), 10, 10, 0.5))
