# 01 · Python: exercises

Each `.py` file is a worksheet. Its top docstring explains the goal, and every function says what it should return. Replace each `raise NotImplementedError(...)` with your code, then run its tests.

```powershell
uv run pytest modules/01_Python                                               # every Python exercise
uv run pytest modules/01_Python/exercises/tests/test_ex01_facade_grid.py      # just one
uv run python modules/01_Python/exercises/ex01_facade_grid.py                 # run it and see the output
```

A test run shows a dot (or `PASSED`) for each passing test and an `F` for each failure, followed by what the test expected and what your code gave. Red is information, not judgement. At the start everything fails, and that's the point.

| # | File | Topic | Task |
|---|---|---|---|
| 1 | `ex01_facade_grid.py` | variables, lists, loops | P1 |
| 2 | `ex02_stairs.py` | functions, if/else, floating-point care | P2 |
| 3 | `ex03_room_acoustics.py` | classes and objects | P3 |
| 4 | `ex04_power_budget.py` | inheritance | P4 |
| 5 | `ex05_files_json.py` | files, JSON, CSV | P5 |
| 6 | `ex06_compas_geometry.py` | using a library: COMPAS | P6 |
| 7 | [`ex07_grasshopper.md`](ex07_grasshopper.md) + `gh_canopy.py` | your code inside Grasshopper | P7 |

**Stuck?** In Claude Code, type `/hint ex03_room_acoustics`. It gives a graded hint, not the answer. Ask again for a bigger one.
