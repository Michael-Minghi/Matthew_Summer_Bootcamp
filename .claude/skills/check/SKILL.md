---
name: check
description: Run the bootcamp tests for one module (or everything) and explain the results to Matthew in plain language.
argument-hint: "[module, e.g. 01_Python - leave blank for everything]"
---

Check Matthew's progress with the tests. Requested: $ARGUMENTS

1. Run the tests:
   - a module was given: `uv run pytest modules/<module> -q` (accept `01_Python` or `modules/01_Python`); a path: `uv run pytest <path> -q`
   - nothing given: `uv run pytest -q` (repo health), then `uv run pytest modules/01_Python modules/02_Claude modules/03_Input_OpenCV -q` (all exercises)
2. Summarise per exercise file: how many tests pass and how many fail.
3. Group the failures:
   - `NotImplementedError` means not started yet. List those calmly; it's normal.
   - Real failures: one plain-language line each about what the test expected and what his code did. Don't paste tracebacks unless he asks, and don't fix his code (offer `/hint` instead).
4. If a repo-health test in `tests/` fails, that's different: explain it and help fix it. The usual cases are a stale README map (`uv run python tools/update_structure.py`) or a plan out of step (`uv run python tools/planner.py check`, then `update`). If they recur, check that the hooks are on: `git config core.hooksPath` should say `.githooks`.
5. If an exercise's tests all pass and its task isn't ticked yet, suggest `/done <task>` (the task id is in the module's exercise table).
6. End with one suggestion for what to work on next.
