<!-- planner:header · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
# Week 2 · Python and design

**Mon 14 – Sun 20 Dec 2026** · Phase A: Foundations · 5 sessions (about 15 hours)

> **Goal:** From Python objects to geometry in Rhino: the auditorium demo, COMPAS and Grasshopper.
<!-- /planner:header -->

## Why this week matters

This is Michael's way of working at ETH, in miniature: write the logic in plain Python, use a library (COMPAS) for the geometry, and see the result in Grasshopper and Rhino. By Friday a few lines of your own code draw a canopy in Rhino.

## Sessions

| Session | Do | Tasks |
|---|---|---|
| 1 | The parametric auditorium: read it top to bottom, then run it | P8 |
| 2 | Change three of the auditorium's parameters and explain what happens; then the power budget | P8, P4 |
| 3 | Files and JSON | P5 |
| 4 | COMPAS geometry | P6 |
| 5 | Your canopy in Grasshopper and Rhino; then install TouchDesigner and watch its first videos | P7, T1 |

## Tasks

<!-- planner:tasks · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| ID | Task | Est. | Needs | Material | Output | Priority | Status |
|---|---|---|---|---|---|---|---|
| P4 | Power budget (ex04) | 0.5 S | [P3](../week-01_foundations/) | [ex04_power_budget.py](../../modules/01_Python/exercises/ex04_power_budget.py) | tests pass | must | to do |
| P5 | Files and JSON (ex05) | 0.5 S | [P3](../week-01_foundations/) | [ex05_files_json.py](../../modules/01_Python/exercises/ex05_files_json.py) | tests pass | must | to do |
| P8 | The parametric auditorium (demo) | 1 S | [P3](../week-01_foundations/) | [01_Python/demo](../../modules/01_Python/demo/README.md) | your variant, in the logbook | must | to do |
| P6 | COMPAS geometry (ex06) | 1 S | P8 | [ex06_compas_geometry.py](../../modules/01_Python/exercises/ex06_compas_geometry.py) | tests pass | must | to do |
| P7 | A canopy in Grasshopper (ex07) | 1 S | P6 | [ex07_grasshopper.md](../../modules/01_Python/exercises/ex07_grasshopper.md) | a screenshot of the canopy in Rhino | must | to do |
| T1 | Install TouchDesigner, first videos | 0.5 S | — | [04_Interaction_TouchDesigner](../../modules/04_Interaction_TouchDesigner/README.md) | TouchDesigner opens | should | to do |

**Load:** 4.5 of 5 sessions planned (must and should). **Progress:** 0 of 5 core tasks done, 0 of 6 in all.
<!-- /planner:tasks -->

## Done when

- `uv run pytest modules/01_Python` passes, COMPAS included;
- a screenshot of your canopy in Rhino is in the logbook;
- TouchDesigner opens with a Non-Commercial key.

## Watch out for

- **Rhino runs Python 3.9.** Code meant for Rhino can't use `match` or `X | Y` type hints ([conventions](../../docs/conventions.md)).
- **The first script with `# r: compas` takes a while** in Rhino: it's installing COMPAS.
- **Grasshopper needs the full path** to your repository's folder; the exercise shows where to put it.

## Close the week

1. Tick every finished task in the planner, so `planner/plan.json` is up to date.
2. Write your [`logbook.md`](logbook.md): the session lines, then the reflection ([template](../LOGBOOK_TEMPLATE.md), or `/logbook 2`).
3. Run `/review`, then push and open the pull request for `week-02`.
