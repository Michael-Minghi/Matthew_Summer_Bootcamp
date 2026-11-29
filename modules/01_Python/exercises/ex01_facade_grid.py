"""Exercise 1 - Facade grid (variables, lists, loops)

Goal: describe a panelised facade with numbers, then draw it in the terminal.
You'll practise: variables, arithmetic, lists, tuples, for-loops, range(), f-strings.

How to work:
  1. Read a function's docstring - it says exactly what to return.
  2. Replace the `raise NotImplementedError(...)` line with your code.
  3. Check your work:
         uv run pytest modules/01_Python/exercises/tests/test_ex01_facade_grid.py
  4. See it run:
         uv run python modules/01_Python/exercises/ex01_facade_grid.py
Stuck? In Claude Code type:  /hint ex01_facade_grid
"""

from __future__ import annotations

from typing import List, Tuple


def panel_count(columns: int, rows: int) -> int:
    """How many panels are in a grid of `columns` x `rows`?

    >>> panel_count(4, 3)
    12
    """
    raise NotImplementedError("TODO 1: multiply columns by rows")


def grid_points(columns: int, rows: int, spacing_x: float, spacing_y: float) -> List[Tuple[float, float]]:
    """The bottom-left corner of every panel, as (x, y) tuples.

    Start at (0, 0). Go along the bottom row first (left to right),
    then the next row up, and so on.

    >>> grid_points(2, 2, 1.5, 3.0)
    [(0.0, 0.0), (1.5, 0.0), (0.0, 3.0), (1.5, 3.0)]

    Hint: two loops, one inside the other. The OUTER loop goes over the rows.
    """
    raise NotImplementedError("TODO 2: build and return the list of points")


def glass_area(columns: int, rows: int, panel_width: float, panel_height: float,
               frame: float = 0.05) -> float:
    """Total glass area (m2) of the facade.

    Each panel has a frame of width `frame` on all four sides, so the glass in one
    panel is (panel_width - 2 * frame) wide and (panel_height - 2 * frame) high.

    >>> round(glass_area(4, 3, 1.5, 3.0), 2)
    48.72
    """
    raise NotImplementedError("TODO 3: glass of one panel x number of panels")


def checkerboard(columns: int, rows: int) -> List[List[bool]]:
    """Which panels are open (True) in a checkerboard pattern?

    Return one list per row (bottom row first); each row has one bool per column.
    The bottom-left panel is open; neighbours alternate.

    >>> checkerboard(3, 2)
    [[True, False, True], [False, True, False]]

    Hint: a panel is open when (row + column) is an even number. `n % 2 == 0` tests "even".
    """
    raise NotImplementedError("TODO 4: build the nested lists")


def draw(pattern: List[List[bool]]) -> str:
    """Turn a pattern into text, top row first (as you would see the facade). Already done."""
    lines = []
    for row in reversed(pattern):
        lines.append(" ".join("[ ]" if is_open else "[#]" for is_open in row))
    return "\n".join(lines)


if __name__ == "__main__":
    columns, rows = 6, 4
    print(f"A {columns} x {rows} facade has {panel_count(columns, rows)} panels.")
    print(f"First corners: {grid_points(columns, rows, 1.5, 3.0)[:3]} ...")
    print(f"Glass area: {glass_area(columns, rows, 1.5, 3.0):.2f} m2")
    print(draw(checkerboard(columns, rows)))
