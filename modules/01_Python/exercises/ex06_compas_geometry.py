"""Exercise 6 - A folded canopy with COMPAS (using an existing library)

Goal: generate a folded timber canopy over a stage as real geometry objects.
You'll practise: importing and using a library, reading its documentation,
COMPAS Points / Polylines / Translations.

COMPAS is an open-source framework for computational design, developed at
ETH Zurich. It gives you geometry objects that know about themselves
(polyline.length, point.distance_to_point(...)) and can be drawn in Rhino,
Grasshopper and Blender. Docs: https://compas.dev/compas/latest/

This file must also run inside Rhino 8 (exercise 7), which uses Python 3.9.

Check:  uv run pytest modules/01_Python/exercises/tests/test_ex06_compas_geometry.py
Run:    uv run python modules/01_Python/exercises/ex06_compas_geometry.py
Stuck?  /hint ex06_compas_geometry
"""

from __future__ import annotations

from typing import List

from compas.geometry import Point, Polyline, Translation


def fold_profile(span: float, folds: int, height: float) -> Polyline:
    """A zig-zag profile in the XZ plane, from x = 0 to x = span (y = 0 everywhere).

    The points alternate valley, peak, valley, peak ... valley:
    valleys at z = 0, peaks at z = height, all evenly spaced along x.
    With `folds` peaks there are 2 x folds + 1 points.

    Example: fold_profile(6, 3, 1) has 7 points:
        (0,0,0) (1,0,1) (2,0,0) (3,0,1) (4,0,0) (5,0,1) (6,0,0)

    Hint: point i (counting from 0) has x = i * span / (2 * folds), and is a
    peak when i is odd.
    """
    raise NotImplementedError("TODO 1: make a list of Point(x, 0, z), then return Polyline(points)")


def rib_polylines(span: float, folds: int, height: float, depth: float, count: int) -> List[Polyline]:
    """`count` copies of the profile, evenly spaced along Y from y = 0 to y = depth.

    With count = 4 and depth = 3 the copies sit at y = 0, 1, 2 and 3.
    (If count is 1, just return the one profile at y = 0.)

    Use COMPAS transformations rather than rebuilding the points:
        T = Translation.from_vector([0, y, 0])
        copy = profile.transformed(T)
    """
    raise NotImplementedError("TODO 2")


def total_length(polylines: List[Polyline]) -> float:
    """Total length of all polylines (each COMPAS Polyline has a .length)."""
    raise NotImplementedError("TODO 3")


def summary(span: float = 12.0, folds: int = 6, height: float = 1.2,
            depth: float = 8.0, count: int = 9) -> str:
    """Already done: describes the canopy using your three functions."""
    ribs = rib_polylines(span, folds, height, depth, count)
    first = ribs[0]
    return (f"{count} ribs, each {first.length:.2f} m long with {len(first.points)} points; "
            f"{total_length(ribs):.1f} m of timber in total.")


if __name__ == "__main__":
    print(summary())
    print("First rib starts at", rib_polylines(12, 6, 1.2, 8, 9)[0].points[0])
