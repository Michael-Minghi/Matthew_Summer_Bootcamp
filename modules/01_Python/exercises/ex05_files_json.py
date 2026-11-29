"""Exercise 5 - Saving and loading designs (files, JSON, CSV)

Goal: save design options to files that other programs can read. JSON is how
Python, Grasshopper, TouchDesigner and the web share structured data; CSV opens in Excel.
You'll practise: dictionaries, pathlib, the json and csv modules, `with open(...)`.

Check:  uv run pytest modules/01_Python/exercises/tests/test_ex05_files_json.py
Run:    uv run python modules/01_Python/exercises/ex05_files_json.py
Stuck?  /hint ex05_files_json
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any, Dict, List

HERE = Path(__file__).resolve().parent


def save_design(design: Dict[str, Any], path: Path) -> None:
    """Write `design` to `path` as nicely indented JSON (indent=2).

    Create the parent folder first if it doesn't exist:
        path.parent.mkdir(parents=True, exist_ok=True)
    """
    raise NotImplementedError("TODO 1")


def load_design(path: Path) -> Dict[str, Any]:
    """Read a JSON file written by save_design() and return the dictionary."""
    raise NotImplementedError("TODO 2")


def make_variants(base: Dict[str, Any], key: str, values: List[Any]) -> List[Dict[str, Any]]:
    """One copy of `base` per value, with `key` set to that value and "name" set to
    f"{base['name']} / {key}={value}".

    `base` itself must NOT change.

    >>> make_variants({"name": "hall", "rows": 12}, "rows", [10, 14])
    [{'name': 'hall / rows=10', 'rows': 10}, {'name': 'hall / rows=14', 'rows': 14}]

    Hint: {**base} or dict(base) makes a (shallow) copy of a dictionary.
    """
    raise NotImplementedError("TODO 3")


def export_csv(designs: List[Dict[str, Any]], path: Path) -> None:
    """Write the designs as a table: one row per design, one column per key.

    Use the keys of the first design as the header. csv.DictWriter does the work.
    Open the file with newline="" (otherwise Windows adds blank lines).
    """
    raise NotImplementedError("TODO 4")


if __name__ == "__main__":
    base = {"name": "studio theatre", "rows": 12, "c_value": 0.12, "width": 14.0}
    variants = make_variants(base, "rows", [8, 12, 16, 20])
    out = HERE / "output"
    save_design(base, out / "base.json")
    print("Loaded back:", load_design(out / "base.json"))
    export_csv(variants, out / "variants.csv")
    print(f"Wrote {len(variants)} variants to {out / 'variants.csv'} - open it in Excel.")
