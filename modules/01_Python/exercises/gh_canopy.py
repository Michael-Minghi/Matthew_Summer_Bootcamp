#! python3
# r: compas
# pyright: reportUndefinedVariable=false
"""Exercise 7 - Grasshopper (Rhino 8) Python 3 Script component for the canopy from exercise 6.

Instructions: modules/01_Python/exercises/ex07_grasshopper.md

Inputs to add on the component (zoom in, click +):  span, folds, height, depth, count
Outputs:                                            ribs, length
The "# r: compas" line above installs COMPAS into Rhino's own Python the first
time this runs (Rhino shows a progress bar; it can take a minute).
"""

import importlib
import sys

import Rhino.Geometry as rg

# TODO 1: the folder on YOUR computer that contains ex06_compas_geometry.py
EXERCISES_FOLDER = r"C:\Users\YOUR-NAME\Documents\GitHub\Matthew_Summer_Bootcamp\01_Python\exercises"

if EXERCISES_FOLDER not in sys.path:
    sys.path.append(EXERCISES_FOLDER)

import ex06_compas_geometry as canopy  # noqa: E402

importlib.reload(canopy)  # so edits saved in VS Code show up when the component re-runs


def value(name, default):
    given = globals().get(name)
    return default if given is None else given


def compas_polyline_to_rhino(polyline):
    """COMPAS Polyline -> Rhino curve. TODO 2: read this and make sure you understand each line."""
    rhino_polyline = rg.Polyline()
    for point in polyline.points:
        rhino_polyline.Add(rg.Point3d(point.x, point.y, point.z))
    return rhino_polyline.ToNurbsCurve()


compas_ribs = canopy.rib_polylines(
    span=float(value("span", 12.0)),
    folds=int(value("folds", 6)),
    height=float(value("height", 1.2)),
    depth=float(value("depth", 8.0)),
    count=int(value("count", 9)),
)

ribs = [compas_polyline_to_rhino(p) for p in compas_ribs]
length = canopy.total_length(compas_ribs)
# TODO 3 (stretch): add an output "surfaces" that lofts neighbouring ribs into a folded plate.
#   Hint: rg.Brep.CreateFromLoft(curves, rg.Point3d.Unset, rg.Point3d.Unset, rg.LoftType.Straight, False)
