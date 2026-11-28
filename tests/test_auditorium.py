"""Repo-health tests for the 01_Python demo (auditorium.py). Run: uv run pytest"""

import json

import pytest

from auditorium import MATERIALS, SEATED_EYE_HEIGHT, Auditorium, Surface, sabine_rt60


def test_every_row_sees_over_the_row_in_front():
    hall = Auditorium(rows=15, c_value=0.09)
    rows = hall.seating_rows()
    assert len(rows) == 15
    assert rows[0].clearance is None
    for row in rows[1:]:
        assert row.clearance >= 0.09 - 1e-9


def test_without_rounding_the_clearance_is_exact():
    hall = Auditorium(rows=5, c_value=0.12, riser_step=0)
    for row in hall.seating_rows()[1:]:
        assert row.clearance == pytest.approx(0.12)


def test_risers_follow_the_formula():
    hall = Auditorium(rows=2, row_depth=0.9, first_row_distance=4.0, stage_height=0.9,
                      c_value=0.12, riser_step=0)
    first = hall.seating_rows()[0]
    eye = SEATED_EYE_HEIGHT - 0.9
    assert first.riser == pytest.approx((eye + 0.12) * (4.0 + 0.9) / 4.0 - eye)


def test_rows_get_higher_and_further():
    rows = Auditorium(rows=10).seating_rows()
    for a, b in zip(rows, rows[1:]):
        assert b.distance > a.distance
        assert b.floor_level >= a.floor_level
    assert rows[-1].riser == 0


def test_sabine():
    surfaces = [Surface("all", 100, MATERIALS["acoustic_panel"])]
    assert sabine_rt60(1000, surfaces) == pytest.approx(0.161 * 1000 / 85)


def test_harder_finishes_ring_longer():
    soft = Auditorium()
    hard = Auditorium(finishes={k: "concrete" for k in soft.finishes})
    assert hard.reverberation_time() > soft.reverberation_time()


def test_volume_is_less_than_the_box():
    hall = Auditorium()
    assert 0 < hall.volume() < hall.width * hall.length * hall.room_height


def test_geometry_shapes():
    hall = Auditorium(rows=4)
    assert len(hall.row_outlines()) == 4
    assert all(outline[0] == outline[-1] for outline in hall.row_outlines())   # closed
    assert len(hall.sightlines()) == 4
    assert len(hall.section_profile()) == 8


def test_report_and_json():
    hall = Auditorium(rows=3)
    assert "Reverberation time" in hall.report()
    data = json.loads(hall.to_json())
    assert data["inputs"]["rows"] == 3
    assert len(data["rows"]) == 3


def test_to_compas():
    pytest.importorskip("compas")
    from auditorium import to_compas

    geometry = to_compas(Auditorium(rows=3))
    assert len(geometry["rows"]) == 3
    assert geometry["rows"][0].length == pytest.approx(2 * (14.0 + 0.9))
