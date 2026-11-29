#! python3
# pyright: reportUndefinedVariable=false
"""Template for a Grasshopper (Rhino 8) Python 3 Script component that uses code from this repo.

Pattern: keep the real logic in a normal .py file you edit in VS Code (and can test
with pytest). The Grasshopper component only (1) finds that file, (2) passes
inputs in, (3) converts results into Rhino geometry.

Setup:
  * Maths tab > Script > "Python 3 Script". Zoom in and use (+) to add inputs/outputs.
  * Right-click an input > Type hint to set float/int if needed.
  * If your module needs a library from PyPI, add a line like:  # r: compas
    (just under the first line). Rhino installs it for its own Python 3.9.
"""

import importlib
import sys

import Rhino.Geometry as rg

# 1. Where your module lives on THIS computer (the r"..." keeps the backslashes).
MODULE_FOLDER = r"C:\Users\YOUR-NAME\Documents\GitHub\Matthew_Summer_Bootcamp\01_Python\exercises"
if MODULE_FOLDER not in sys.path:
    sys.path.append(MODULE_FOLDER)

import my_module  # noqa: E402  - replace with your file name, without .py

importlib.reload(my_module)  # pick up edits you saved in VS Code


def value(name, default):
    """Use the input if it's connected, otherwise a default."""
    given = globals().get(name)
    return default if given is None else given


def to_point3d(p):
    """(x, y, z) tuple or COMPAS Point -> Rhino Point3d."""
    return rg.Point3d(float(p[0]), float(p[1]), float(p[2]))


# 2. Inputs -> your code
result = my_module.do_something(size=float(value("x", 1.0)))

# 3. Your results -> Rhino geometry on the outputs
a = [to_point3d(p) for p in result]
