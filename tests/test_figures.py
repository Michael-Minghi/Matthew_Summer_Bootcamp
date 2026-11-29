"""Repo-health tests for the docs' figures (tools/draw_figures.py) and the drawing kit (tools/skin.py).

Run: uv run pytest
"""

import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

import draw_figures
import skin

ROOT = Path(__file__).resolve().parent.parent
NS = "{http://www.w3.org/2000/svg}"


def test_docs_figures_are_current():
    """If this fails: run `uv run python tools/draw_figures.py` and commit the SVGs."""
    assert draw_figures.main(["--check"]) == 0


@pytest.mark.parametrize("name", sorted(draw_figures.FIGURES))
def test_docs_figures_are_well_formed_accessible_and_small(name):
    root = ET.parse(ROOT / draw_figures.OUT / name).getroot()
    assert root.find(NS + "title").text and root.find(NS + "desc").text
    # nodes are drawn as a paper mask plus a box with rx="6": at most twelve per figure
    boxes = [r for r in root.iter(NS + "rect") if r.get("rx") == "6" and r.get("fill") != skin.PAPER]
    assert 0 < len(boxes) <= 12
    # one accent: the focal box
    assert sum(1 for r in boxes if r.get("stroke") == skin.ACCENT) == 1


def test_route_turns_corners_without_diagonals():
    path = skin.route([(0, 0), (40, 0), (40, 40)])
    assert path.startswith("M0,0") and path.endswith("L40,40") and "Q40,0" in path


def test_text_is_escaped():
    assert "&lt;b&gt;" in skin.text(0, 0, "<b>")
