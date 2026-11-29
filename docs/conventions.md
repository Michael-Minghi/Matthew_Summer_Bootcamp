# Conventions

> The rules every script, sketch, TouchDesigner project and commit in this repo follows

They're written down once, here. [`CLAUDE.md`](../CLAUDE.md) points Claude at this page, so you and your assistant follow the same rules.

## Python

- **Always through uv:** `uv sync`, `uv run python <file>`, `uv run pytest <path>`, `uv add <library>`. Never `pip install`.
- The repo's Python is **3.11**, the same as TouchDesigner's.
- **Code that runs in Rhino stays Python 3.9-compatible** (Rhino 8's Python): `modules/01_Python/demo/auditorium.py`, `modules/01_Python/exercises/ex06_compas_geometry.py` and every `gh_*.py`. So no `match`, and no `X | Y` type hints that run.
- Shared code goes in `src/bootcamp/` only when two or more scripts need it. Exercises don't import from demos.
- The tools in `tools/` use the standard library only, so the Git hooks and GitHub can run them anywhere.

## OSC: Python → TouchDesigner

| | |
|---|---|
| Python → TouchDesigner | `127.0.0.1`, port **7000** |
| TouchDesigner → Python | port **7001** |
| Addresses | flat and lower-case: `/presence_x`, `/hand_pinch` |
| Values | **0..1**, with **y pointing up** (1 = the top of the picture) |
| Watch them | `uv run python tools/osc_monitor.py` (`--port 7001` for the way back) |

## Serial: computer ↔ Arduino

**115200** baud, one ASCII line per message, `KEY,VALUE`, ending in `\n` only.

| Direction | Message | Meaning |
|---|---|---|
| computer → Arduino | `L,0`…`L,255` | LED brightness |
| | `S,0`…`S,180` | servo angle (degrees) |
| | `N,0`…`N,100` | LED strip: how much is lit (%) |
| Arduino → computer | `P,0`…`P,1023` | potentiometer (knob) |
| | `D,<cm>` | distance; `D,-1` = nothing in range |
| | `READY` | once, when the sketch starts |

Only one program can open the port at a time. Unknown keys are ignored.

## TouchDesigner

- `.toe` files are binary. **Python lives in `.py` files** in a `scripts/` folder next to the `.toe`, each linked to a DAT (*File* + *Sync to File*), so Git shows every change.
- In *Edit → Preferences*, turn off *Increment Filename on Save* and *Create Link Filename on Save*.
- Never commit `Backup/` or `*CrashAutoSave*` (already in `.gitignore`).
- Names: `null_*` at the end of every chain (`null_hand`), `out_*` for final images (`out_visual`).

## Arduino

- A sketch's folder and its `.ino` share a name (`serial_bridge/serial_bridge.ino`).
- Interactive sketches time things with `millis()`, not long `delay()`s.
- Pins and wiring are written at the top of every sketch.

## The plan, the weeks and Git

- **The plan lives in [`planner/plan.json`](../planner/plan.json).** The week pages' headers and task tables, the planner's tables and figures are generated from it, between `<!-- planner:… -->` markers: never edit those by hand.
- **Task ids** are a track letter and a number: F Foundations, P Python and design, C Claude, V Vision, T TouchDesigner, A Arduino, R References, X Capstone. `V2` is vision task 2.
- **Matthew ticks; Michael plans.** Task statuses change whenever a task is done. Weeks, dates and tasks change only with Michael.
- **One branch per week:** `week-01`, `week-02`… (or `week-05-colour-tracking`). Never commit to `main` directly; the `pre-push` hook stops pushes to it.
- **Small commits with clear messages,** in the imperative: `Add colour mask to ex02`.
- **A pull request every Friday,** from the template. Michael reviews and merges.
- **Generated parts stay current by themselves:** the `pre-commit` hook redraws the repository map in the README and everything drawn from the plan. GitHub checks both on every pull request.

## Files and media

- No video or large renders in Git. Screenshots and short GIFs under 5 MB go in a `media/` folder next to the page that shows them.
- Never commit photos or videos of people without their consent. (`recordings/` is ignored by Git.)
- Never commit passwords, keys or tokens.

## Writing

- Short sentences. Say what something does before how.
- Dates as `YYYY-MM-DD` in file names and logs.
- British spelling (*colour*, *centre*), as in Australia.
