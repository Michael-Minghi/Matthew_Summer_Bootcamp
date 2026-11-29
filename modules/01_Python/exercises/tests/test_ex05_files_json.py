"""Tests for exercise 5. Run: uv run pytest modules/01_Python/exercises/tests/test_ex05_files_json.py

`tmp_path` is a pytest feature: a fresh empty folder for each test, deleted afterwards.
"""

import csv
import json

from ex05_files_json import export_csv, load_design, make_variants, save_design

DESIGN = {"name": "hall", "rows": 12, "c_value": 0.12, "finishes": {"ceiling": "timber"}}


def test_save_creates_folders_and_valid_json(tmp_path):
    path = tmp_path / "nested" / "folder" / "design.json"
    save_design(DESIGN, path)
    assert path.exists()
    assert json.loads(path.read_text(encoding="utf-8")) == DESIGN


def test_save_is_indented(tmp_path):
    path = tmp_path / "design.json"
    save_design(DESIGN, path)
    assert "\n  " in path.read_text(encoding="utf-8")


def test_round_trip(tmp_path):
    path = tmp_path / "design.json"
    save_design(DESIGN, path)
    assert load_design(path) == DESIGN


def test_make_variants():
    variants = make_variants({"name": "hall", "rows": 12}, "rows", [10, 14])
    assert variants == [{"name": "hall / rows=10", "rows": 10}, {"name": "hall / rows=14", "rows": 14}]


def test_make_variants_leaves_base_alone():
    base = {"name": "hall", "rows": 12}
    make_variants(base, "rows", [1, 2, 3])
    assert base == {"name": "hall", "rows": 12}


def test_export_csv(tmp_path):
    path = tmp_path / "variants.csv"
    designs = make_variants({"name": "hall", "rows": 12, "width": 14.0}, "rows", [8, 16])
    export_csv(designs, path)
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 2
    assert rows[0]["name"] == "hall / rows=8"
    assert rows[1]["rows"] == "16"     # CSV stores everything as text
    assert list(rows[0].keys()) == ["name", "rows", "width"]
