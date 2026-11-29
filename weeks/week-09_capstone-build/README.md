<!-- planner:header · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
# Week 9 · Capstone: build

**Mon 1 – Sun 7 Feb 2027** · Phase D: Capstone · 5 sessions (about 15 hours)

> **Goal:** A proposal agreed with Michael, then the ugliest version of your capstone that works end to end.
<!-- /planner:header -->

## Why this week matters

Two weeks to make one thing work, for real. The [brief](../../capstone/README.md) asks for a space that responds to a person, built from what you've learned. This week is about getting the whole chain running once, however rough. **The ugliest version that works beats the beautiful one that doesn't.**

## Sessions

| Session | Do | Tasks |
|---|---|---|
| 1 | The proposal: concept, sketch, system diagram, parts list. Run `/plan` with Claude | X1 |
| 2 | Open the proposal as a pull request and agree it with Michael; start the build | X1, X2 |
| 3 | Input to TouchDesigner to output, end to end, with fake data where needed | X2 |
| 4 | Keep going until the chain runs once | X2 |
| 5 | Your position statement; the Friday wrap-up | R10 |

## Tasks

<!-- planner:tasks · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| ID | Task | Est. | Needs | Material | Output | Priority | Status |
|---|---|---|---|---|---|---|---|
| X1 | Capstone proposal | 1 S | [T8](../week-08_full-chain/) | [capstone](../../capstone/README.md) | proposal merged | must | to do |
| X2 | The ugliest version that works | 2 S | X1 | [capstone](../../capstone/README.md) | the chain runs once | must | to do |
| R10 | Position statement | 0.5 S | [R4](../week-04_holiday-touchdesigner/) | [06_References/exercises](../../modules/06_References/exercises/README.md) | notes/position_statement.md | must | to do |

**Load:** 3.5 of 5 sessions planned (must and should). **Progress:** 0 of 3 core tasks done, 0 of 3 in all.
<!-- /planner:tasks -->

## Done when

- the proposal is merged;
- the full chain has run once, end to end;
- your position statement is in [`modules/06_References/notes/`](../../modules/06_References/notes/).

## Watch out for

- **Commit at every working state.** Then you can always get back.
- **A backup for every part:** `tools/osc_test_sender.py` for the input, a recorded video for the output.
- **Small beats ambitious.** One clear response done well reads better than five half-working ones.

## Close the week

1. Tick every finished task in the planner, so `planner/plan.json` is up to date.
2. Write your [`logbook.md`](logbook.md): the session lines, then the reflection ([template](../LOGBOOK_TEMPLATE.md), or `/logbook 9`).
3. Run `/review`, then push and open the pull request for `week-09`.
