"""Tests for exercise 3. Run: uv run pytest modules/01_Python/exercises/tests/test_ex03_room_acoustics.py"""

import pytest

from ex03_room_acoustics import ACOUSTIC_PANEL, CARPET, CONCRETE, TIMBER, Room, Surface


def test_surface_absorption_area():
    s = Surface("back wall", 40, ACOUSTIC_PANEL)
    assert s.name == "back wall"
    assert s.absorption_area() == pytest.approx(34.0)


def test_room_volume():
    assert Room("box", 10, 20, 5).volume() == pytest.approx(1000)


def test_each_room_has_its_own_surface_list():
    a, b = Room("a", 1, 1, 1), Room("b", 1, 1, 1)
    a.add_surface(Surface("floor", 1, CARPET))
    assert len(a.surfaces) == 1
    assert len(b.surfaces) == 0


def test_add_box_finishes():
    room = Room("box", 10, 20, 5)
    room.add_box_finishes(floor=CARPET, ceiling=TIMBER, walls=CONCRETE)
    names = sorted(s.name for s in room.surfaces)
    assert names == ["ceiling", "floor", "walls"]
    areas = {s.name: s.area for s in room.surfaces}
    assert areas["floor"] == pytest.approx(200)
    assert areas["walls"] == pytest.approx(300)   # 2 x (10 + 20) x 5


def test_reverberation_time():
    room = Room("box", 10, 20, 5)
    room.add_box_finishes(floor=CARPET, ceiling=TIMBER, walls=CONCRETE)
    # A = 200*0.25 + 200*0.10 + 300*0.02 = 76 ; RT60 = 0.161 * 1000 / 76
    assert room.total_absorption() == pytest.approx(76)
    assert room.reverberation_time() == pytest.approx(0.161 * 1000 / 76)


def test_reverberation_time_without_absorption_is_an_error():
    with pytest.raises(ValueError):
        Room("empty", 5, 5, 3).reverberation_time()
