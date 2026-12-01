# Matthew's Summer Bootcamp

> Eleven weeks from "I've never used VS Code" to building responsive spaces: **camera → TouchDesigner → Arduino**, with Python, Rhino and Claude Code along the way.

A course, a toolkit and a practice project in one, built to prepare Matthew for his Master of Architecture thesis at the University of Melbourne, which starts early in 2027. Michael set it up and reviews the work every week.

> [!NOTE]
> **AI assistants:** read [`CLAUDE.md`](CLAUDE.md) first. It says who Matthew is, how to help (as a tutor), and how the plan works.

![How the pieces fit: a webcam feeds the vision code, which sends OSC to TouchDesigner, the brain; TouchDesigner drives a projector and an Arduino, which drives LEDs and servos and sends sensor values back; below, Python and COMPAS feed Grasshopper and Rhino, with Claude Code beside every step](docs/figures/system_map.svg)

## Start here

| # | Open | When |
|---|---|---|
| 1 | [**Setup**](docs/setup.md): twelve steps, each with a check | once, in week 0 |
| 2 | [**This week**](weeks/): the folder for the current week, with its goal, sessions, tasks and logbook | every Monday |
| 3 | **The planner:** `uv run python tools/planner.py`, then tick tasks as you finish them | every session |
| 4 | [**The modules**](modules/): the material each task points to | whenever a task sends you there |
| 5 | [**GitHub**](docs/github.md): publishing and inviting (Michael); what to do when a push or a pull request goes wrong | when needed |

## The plan

Eleven weeks, from Monday 30 November 2026 to Sunday 14 February 2027, in four phases: **foundations**, two light **holiday** weeks, **interaction** (camera, TouchDesigner, Arduino) and the **capstone**. Every week has a goal, about five sessions of three hours, and a handful of tasks. The bars fill as tasks are ticked off.

![The bootcamp's eleven weeks as a Gantt chart in four phases, each bar filled by the share of its core tasks done; the last week, the crit, is the accent](planner/figures/timeline.svg)

The plan lives in one file, [`planner/plan.json`](planner/plan.json). The week pages' task tables and these figures are drawn from it, and redrawn on every commit. How it works, and what to do when you fall behind: [the planner](planner/README.md).

**What you'll be able to do by the end:**

1. **work like a developer:** VS Code, the terminal, Git branches and pull requests, environments. This repository *is* the practice: its layout, branches, pull requests and README are how real projects are run;
2. **build on existing libraries** (OpenCV, MediaPipe, COMPAS, python-osc, pyserial) and tools (TouchDesigner, Arduino, Rhino) rather than reinvent them;
3. **work with an AI pair-programmer:** Claude Code in VS Code, as a tutor that helps you understand rather than a machine that does it for you;

and you'll finish with **one working responsive prototype**, documented well enough to show a jury.

## Folders

| Folder | What's in it |
|---|---|
| [`weeks/`](weeks/) | **one folder per week:** the plan for the week, its tasks, and your logbook |
| [`planner/`](planner/) | **the plan:** `plan.json`, its rules, and the figures drawn from it |
| [`modules/`](modules/) | **the material:** seven modules, each with a README, a demo, a template and exercises |
| [`capstone/`](capstone/) | the final project's brief; your project goes in `capstone/project/` |
| [`docs/`](docs/) | setup, the GitHub pipeline, the conventions, the figures |
| [`src/bootcamp/`](src/bootcamp/) | the repo's small Python library: camera, hands, OSC, serial, mapping |
| [`tools/`](tools/) | the planner, the setup checker, OSC and serial helpers, the scripts that draw the figures and the map |
| [`tests/`](tests/) | the repository's own tests; each module's exercise tests sit in its `exercises/tests/` |

| Module | Role | By the end you can… |
|---|---|---|
| [00_Foundations](modules/00_Foundations/) | how to work | use VS Code, the terminal, Git branches and pull requests, and uv |
| [01_Python](modules/01_Python/) | design computation | write Python with classes, use COMPAS, and run your code in Grasshopper and Rhino 8 |
| [02_Claude](modules/02_Claude/) | your assistant | use Claude Code well: hints, plans, reviews, your own skills |
| [03_Input_OpenCV](modules/03_Input_OpenCV/) | the senses | detect presence, colour, motion and hands with a webcam, and send them as OSC |
| [04_Interaction_TouchDesigner](modules/04_Interaction_TouchDesigner/) | the brain | turn sensor data into visuals, cues and hardware control in TouchDesigner |
| [05_Output_Arduino](modules/05_Output_Arduino/) | the hands | drive LEDs and servos and read sensors from Python and TouchDesigner |
| [06_References](modules/06_References/) | the thinking | analyse precedents and readings, and say where your work stands |
| [capstone](capstone/) | all together | build, test and present one responsive space |

## Getting help

1. **The week's page**, then the module's README and the official docs it links to.
2. **Claude Code:** `/today` to plan a session, `/hint <exercise>` for a graded hint, `/check` to explain test results, `/done <task>` to tick a task once its tests pass.
3. **Michael:** comment on your pull request, or open an *Issue* on GitHub for anything bigger.
4. **Error messages are information.** Read the last line first, then search for it, or paste it to Claude.

The rules everything follows (ports, the serial protocol, Git): [conventions](docs/conventions.md).

## Repository map

Drawn by [`tools/update_structure.py`](tools/update_structure.py) from the files in Git, and redrawn by the [Git hook](.githooks/pre-commit) on every commit. **Don't edit it by hand.** GitHub checks that it's current on every pull request.

<!-- REPO-MAP:START - generated by tools/update_structure.py, do not edit by hand -->
```text
Matthew_Summer_Bootcamp/
├── .claude/                               Claude Code skills (slash commands) for this bootcamp
│   └── skills/
├── .githooks/                             Git hooks: redraw generated parts on commit, stop pushes to main
├── .github/                               pull-request template and automatic checks
│   └── workflows/
├── .vscode/                               VS Code settings and recommended extensions
├── capstone/                              Weeks 9 and 10: one responsive prototype (sense → decide → respond), documented like a real project
│   └── template/
├── docs/                                  Setup, the GitHub pipeline, the conventions and the figures
│   └── figures/
├── modules/                               The material: seven modules, each with a README, a demo, a template and exercises
│   ├── 00_Foundations/
│   ├── 01_Python/
│   ├── 02_Claude/
│   ├── 03_Input_OpenCV/
│   ├── 04_Interaction_TouchDesigner/
│   ├── 05_Output_Arduino/
│   └── 06_References/
├── planner/                               The master plan, plan.json, and everything drawn from it: tick tasks off as you go
│   └── figures/
├── src/                                   our own small Python library, imported as `bootcamp`
│   └── bootcamp/
├── tests/                                 repo-health tests, run with `uv run pytest`
├── tools/                                 Helper scripts: the planner, the setup check, OSC and serial helpers, and what draws the figures
├── weeks/                                 One folder per week: the plan for the week, its tasks, and your logbook
│   ├── week-00_setup/
│   ├── week-01_foundations/
│   ├── week-02_python-and-design/
│   ├── week-03_holiday-reading/
│   ├── week-04_holiday-touchdesigner/
│   ├── week-05_computer-vision/
│   ├── week-06_camera-to-touchdesigner/
│   ├── week-07_arduino-and-sound/
│   ├── week-08_full-chain/
│   ├── week-09_capstone-build/
│   └── week-10_capstone-crit/
├── .gitattributes                         how Git treats line endings and binary files
├── .gitignore                             files Git must never track
├── .python-version                        which Python uv uses (3.11, same as TouchDesigner)
├── CLAUDE.md                              briefing Claude Code reads at the start of every session
├── pyproject.toml                         project recipe: Python version + libraries (managed by uv)
├── README.md                              start here
└── uv.lock                                exact library versions, written by uv (never edit by hand)
```

<details>
<summary>Show every file (176 files)</summary>

```text
Matthew_Summer_Bootcamp/
├── .claude/
│   └── skills/
│       ├── check/
│       │   └── SKILL.md
│       ├── done/
│       │   └── SKILL.md
│       ├── hint/
│       │   └── SKILL.md
│       ├── logbook/
│       │   └── SKILL.md
│       ├── review/
│       │   └── SKILL.md
│       └── today/
│           └── SKILL.md
├── .githooks/
│   ├── pre-commit
│   └── pre-push
├── .github/
│   ├── workflows/
│   │   └── checks.yml
│   └── pull_request_template.md
├── .vscode/
│   ├── extensions.json
│   └── settings.json
├── capstone/
│   ├── template/
│   │   └── CAPSTONE_README_TEMPLATE.md
│   └── README.md
├── docs/
│   ├── figures/
│   │   ├── github_flow.svg
│   │   ├── README.md
│   │   ├── system_map.svg
│   │   └── weekly_loop.svg
│   ├── conventions.md
│   ├── github.md
│   ├── README.md
│   └── setup.md
├── modules/
│   ├── 00_Foundations/
│   │   ├── demo/
│   │   │   ├── first_pull_request.md
│   │   │   └── hello_repo.py
│   │   ├── exercises/
│   │   │   ├── ex01_first_commit.md
│   │   │   ├── ex02_branch_and_pull_request.md
│   │   │   ├── ex03_markdown.md
│   │   │   ├── ex04_uv_add_a_library.md
│   │   │   ├── ex05_merge_conflict.md
│   │   │   └── README.md
│   │   ├── template/
│   │   │   └── PROJECT_README_TEMPLATE.md
│   │   └── README.md
│   ├── 01_Python/
│   │   ├── demo/
│   │   │   ├── auditorium.py
│   │   │   ├── gh_auditorium.py
│   │   │   ├── README.md
│   │   │   └── run_demo.py
│   │   ├── exercises/
│   │   │   ├── tests/
│   │   │   │   ├── test_ex01_facade_grid.py
│   │   │   │   ├── test_ex02_stairs.py
│   │   │   │   ├── test_ex03_room_acoustics.py
│   │   │   │   ├── test_ex04_power_budget.py
│   │   │   │   ├── test_ex05_files_json.py
│   │   │   │   └── test_ex06_compas_geometry.py
│   │   │   ├── ex01_facade_grid.py
│   │   │   ├── ex02_stairs.py
│   │   │   ├── ex03_room_acoustics.py
│   │   │   ├── ex04_power_budget.py
│   │   │   ├── ex05_files_json.py
│   │   │   ├── ex06_compas_geometry.py
│   │   │   ├── ex07_grasshopper.md
│   │   │   ├── gh_canopy.py
│   │   │   └── README.md
│   │   ├── template/
│   │   │   ├── class_template.py
│   │   │   ├── gh_component_template.py
│   │   │   └── script_template.py
│   │   └── README.md
│   ├── 02_Claude/
│   │   ├── demo/
│   │   │   ├── example_session.md
│   │   │   └── README.md
│   │   ├── exercises/
│   │   │   ├── tests/
│   │   │   │   └── test_spot_the_bug.py
│   │   │   ├── ex01_repo_tour.md
│   │   │   ├── ex02_hint_ladder.md
│   │   │   ├── ex03_plan_mode.md
│   │   │   ├── ex04_spot_the_bug.md
│   │   │   ├── ex05_write_your_own_skill.md
│   │   │   ├── README.md
│   │   │   └── spot_the_bug.py
│   │   ├── template/
│   │   │   ├── CLAUDE_TEMPLATE.md
│   │   │   ├── prompt_templates.md
│   │   │   └── SKILL_TEMPLATE.md
│   │   └── README.md
│   ├── 03_Input_OpenCV/
│   │   ├── demo/
│   │   │   ├── hands_to_osc.py
│   │   │   ├── presence_to_osc.py
│   │   │   └── README.md
│   │   ├── exercises/
│   │   │   ├── tests/
│   │   │   │   ├── test_ex02_colour_tracking.py
│   │   │   │   ├── test_ex03_motion_detection.py
│   │   │   │   ├── test_ex04_send_osc.py
│   │   │   │   └── test_ex05_hand_pinch.py
│   │   │   ├── ex01_camera_basics.py
│   │   │   ├── ex02_colour_tracking.py
│   │   │   ├── ex03_motion_detection.py
│   │   │   ├── ex04_send_osc.py
│   │   │   ├── ex05_hand_pinch.py
│   │   │   └── README.md
│   │   ├── template/
│   │   │   └── camera_loop_template.py
│   │   └── README.md
│   ├── 04_Interaction_TouchDesigner/
│   │   ├── demo/
│   │   │   ├── scripts/
│   │   │   │   ├── serial_in_callbacks.py
│   │   │   │   └── serial_out_chopexec.py
│   │   │   └── README.md
│   │   ├── exercises/
│   │   │   ├── ex01_fundamentals.md
│   │   │   ├── ex02_audio_reactive.md
│   │   │   ├── ex03_osc_from_python.md
│   │   │   ├── ex04_serial_to_arduino.md
│   │   │   ├── ex05_cue_system.md
│   │   │   ├── ex06_projection_mapping.md
│   │   │   └── README.md
│   │   ├── template/
│   │   │   ├── scripts/
│   │   │   │   ├── chopexec_template.py
│   │   │   │   └── extension_template.py
│   │   │   └── README.md
│   │   └── README.md
│   ├── 05_Output_Arduino/
│   │   ├── demo/
│   │   │   ├── serial_bridge/
│   │   │   │   └── serial_bridge.ino
│   │   │   ├── README.md
│   │   │   └── send_from_python.py
│   │   ├── exercises/
│   │   │   ├── ex01_blink_morse/
│   │   │   │   └── ex01_blink_morse.ino
│   │   │   ├── ex02_fade/
│   │   │   │   └── ex02_fade.ino
│   │   │   ├── ex03_potentiometer/
│   │   │   │   └── ex03_potentiometer.ino
│   │   │   ├── ex04_servo/
│   │   │   │   └── ex04_servo.ino
│   │   │   ├── ex05_distance_sensor/
│   │   │   │   └── ex05_distance_sensor.ino
│   │   │   ├── ex07_led_strip/
│   │   │   │   └── ex07_led_strip.ino
│   │   │   ├── ex06_python_to_arduino.md
│   │   │   └── README.md
│   │   ├── template/
│   │   │   └── sketch_template/
│   │   │       └── sketch_template.ino
│   │   └── README.md
│   ├── 06_References/
│   │   ├── demo/
│   │   │   └── precedent_example_pulse_room.md
│   │   ├── exercises/
│   │   │   └── README.md
│   │   ├── notes/
│   │   │   └── README.md
│   │   ├── template/
│   │   │   ├── precedent_template.md
│   │   │   └── reading_note_template.md
│   │   └── README.md
│   └── README.md
├── planner/
│   ├── figures/
│   │   ├── timeline.svg
│   │   └── tracks.svg
│   ├── plan.json
│   ├── plan.schema.json
│   └── README.md
├── src/
│   └── bootcamp/
│       ├── __init__.py
│       ├── camera.py
│       ├── hands.py
│       ├── mapping.py
│       ├── osc.py
│       └── serial_link.py
├── tests/
│   ├── test_auditorium.py
│   ├── test_bootcamp_library.py
│   ├── test_figures.py
│   ├── test_planner.py
│   ├── test_update_structure.py
│   └── test_vision_demos.py
├── tools/
│   ├── check_setup.py
│   ├── draw_figures.py
│   ├── list_serial_ports.py
│   ├── osc_monitor.py
│   ├── osc_test_sender.py
│   ├── planner.py
│   ├── planner_page.html
│   ├── README.md
│   ├── skin.py
│   └── update_structure.py
├── weeks/
│   ├── week-00_setup/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── week-01_foundations/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── week-02_python-and-design/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── week-03_holiday-reading/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── week-04_holiday-touchdesigner/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── week-05_computer-vision/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── week-06_camera-to-touchdesigner/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── week-07_arduino-and-sound/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── week-08_full-chain/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── week-09_capstone-build/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── week-10_capstone-crit/
│   │   ├── logbook.md
│   │   └── README.md
│   ├── LOGBOOK_TEMPLATE.md
│   └── README.md
├── .gitattributes
├── .gitignore
├── .python-version
├── CLAUDE.md
├── pyproject.toml
├── README.md
└── uv.lock
```

</details>
<!-- REPO-MAP:END -->

## For Michael

- **Publishing, inviting Matthew, settings and a dry run:** [docs/github.md](docs/github.md), steps A, A2 and B.
- **Re-planning:** change `planner/plan.json` (weeks, tasks, needs) and commit; the hook redraws the week pages and figures. `uv run python tools/planner.py check` validates it first.
- **The exercise tests aren't run on GitHub:** they're meant to fail until Matthew solves them. The pull-request template asks him to paste his results.
- **Written against the official docs, not yet run on hardware:** the TouchDesigner build guide and the Arduino sketches. Treat the first pass as a draft and fix what differs in a pull request. That's good practice for Matthew too.
