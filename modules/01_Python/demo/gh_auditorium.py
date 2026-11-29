#! python3
# pyright: reportUndefinedVariable=false
"""Grasshopper (Rhino 8) Python 3 Script component - draws the auditorium from auditorium.py.

This is the last step of the pipeline:  Python classes  ->  Grasshopper  ->  Rhino.
The maths stays in auditorium.py (which you edit in VS Code); this script only
passes the slider values in and converts the geometry for Rhino.

How to set it up (details in modules/01_Python/demo/README.md):
  1. In Grasshopper: Maths tab > Script > drop a "Python 3 Script" component.
  2. Zoom in on the component and use the (+) buttons to add these INPUTS:
        rows, row_depth, c_value, stage_height, width
     and these OUTPUTS:
        rows_out, stage, sightlines, report
  3. Double-click the component, delete the default code, paste this file.
  4. Change REPO_DEMO_FOLDER below to where modules/01_Python/demo is on YOUR computer.
  5. Connect number sliders to the inputs. Move them and watch Rhino update.

This script converts plain (x, y, z) tuples into Rhino geometry itself, so it
needs nothing extra installed. Exercise 7 (modules/01_Python/exercises) does the same
with COMPAS objects inside Grasshopper.
"""

import importlib
import sys

import Rhino.Geometry as rg

# Step 4: the folder that contains auditorium.py. Keep the r in front of the quotes.
REPO_DEMO_FOLDER = r"C:\Users\YOUR-NAME\Documents\GitHub\Matthew_Summer_Bootcamp\01_Python\demo"

if REPO_DEMO_FOLDER not in sys.path:
    sys.path.append(REPO_DEMO_FOLDER)

import auditorium  # noqa: E402  (imported after we told Python where to find it)

importlib.reload(auditorium)  # re-read the file, so edits you save in VS Code show up


def value(name, default):
    """Use the input if it is connected, otherwise the default."""
    given = globals().get(name)
    return default if given is None else given


def to_rhino_point(p):
    return rg.Point3d(p[0], p[1], p[2])


def to_rhino_polyline(points):
    polyline = rg.Polyline()
    for p in points:
        polyline.Add(to_rhino_point(p))
    return polyline.ToNurbsCurve()


hall = auditorium.Auditorium(
    rows=int(value("rows", 12)),
    row_depth=float(value("row_depth", 0.9)),
    c_value=float(value("c_value", 0.12)),
    stage_height=float(value("stage_height", 0.9)),
    width=float(value("width", 14.0)),
)

rows_out = [to_rhino_polyline(outline) for outline in hall.row_outlines()]
stage = to_rhino_polyline(hall.stage_outline())
sightlines = [rg.LineCurve(to_rhino_point(a), to_rhino_point(b)) for a, b in hall.sightlines()]
report = hall.report()
