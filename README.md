# Matthew's Summer Bootcamp

> Two months from "I've never used VS Code" to building responsive spaces: **camera → TouchDesigner → Arduino**, with Python, Rhino and Claude Code along the way.

This repository is a course, a toolkit and a practice project in one, built to prepare Matthew for his Master of Architecture thesis at the University of Melbourne (starting early 2027). It's set up by his brother Michael, who reviews the work each week.

> [!NOTE]
> **AI assistants:** read [`CLAUDE.md`](CLAUDE.md) first. It explains who Matthew is, how to help (as a tutor), and this repo's conventions.

**Contents:** [What this is](#what-this-is) · [How it fits together](#how-it-fits-together) · [Setup](#setup-windows-step-by-step) · [First day](#first-day) · [How to work here](#how-to-work-here) · [**Roadmap**](#roadmap) · [Conventions](#conventions) · [Getting help](#getting-help) · [Repository map](#repository-map) · [For Michael](#for-michael)

---

## What this is

Over about eight weeks of work (December to mid-February) you'll learn to:

1. **work like a developer:** VS Code, the terminal, Git and GitHub, environments. This repository *is* the practice: its layout, branches, pull requests and README are how real projects are run;
2. **stand on the shoulders of existing libraries** (OpenCV, MediaPipe, COMPAS, python-osc, pyserial) and tools (TouchDesigner, Arduino, Rhino) rather than reinventing them;
3. **work with an AI pair-programmer:** Claude Code in VS Code, as a tutor that helps you understand rather than a machine that does it for you;

and finish with **one working responsive prototype**, documented well enough to show a jury.

### Modules

Every module has the same four parts: **`README.md`** (why it matters + official links) · **`demo/`** (complete, read and run it) · **`template/`** (copy it to start your own) · **`exercises/`** (do them, with tests where possible).

| Module | Role | By the end you can… |
|---|---|---|
| [00_Foundations](00_Foundations/) | how to work | use VS Code, the terminal, Git branches and pull requests, and uv |
| [01_Python](01_Python/) | design computation | write Python with classes, use COMPAS, and run your code in Grasshopper and Rhino 8 |
| [02_Claude](02_Claude/) | your assistant | use Claude Code well: hints, plans, reviews, your own skills |
| [03_Input_OpenCV](03_Input_OpenCV/) | the senses | detect presence, colour, motion and hands with a webcam, and send them as OSC |
| [04_Interaction_TouchDesigner](04_Interaction_TouchDesigner/) | the brain | turn sensor data into visuals, cues and hardware control in TouchDesigner |
| [05_Output_Arduino](05_Output_Arduino/) | the hands | drive LEDs and servos and read sensors from Python and TouchDesigner |
| [06_References](06_References/) | the thinking | analyse precedents and readings, and say where your work stands |
| [07_Capstone](07_Capstone/) | all together | build, test and present one responsive space |

## How it fits together

```mermaid
flowchart LR
  subgraph design["01 · Design computation"]
    direction TB
    py["Python + COMPAS"] --> gh["Grasshopper"] --> rh["Rhino 8"]
  end
  subgraph live["The live system"]
    direction LR
    cam["webcam"] --> cv["03 · Input<br/>OpenCV / MediaPipe<br/>(Python)"]
    cv -- "OSC :7000" --> td["04 · Brain<br/>TouchDesigner"]
    td -- "serial 115200" --> ard["05 · Output<br/>Arduino"]
    ard -- "sensor values" --> td
    td --> av["projector · screen · sound"]
    ard --> phys["LEDs · servos"]
  end
  claude["02 · Claude Code<br/>tutor in VS Code"] -.-> design
  claude -.-> live
  refs["06 · References"] -.-> cap["07 · Capstone"]
  design --> cap
  live --> cap
```

Behind it: a small shared Python library in [`src/bootcamp/`](src/bootcamp/) (camera, hand tracking, OSC, serial, mapping), helper scripts in [`tools/`](tools/), and tests that keep everything honest.

---

## Setup (Windows), step by step

About 1–2 hours, in this order. Each step ends with a **check**.

> [!IMPORTANT]
> Keep your code in a plain folder such as `C:\Users\<you>\Code\`, **not** inside OneDrive (on many laptops `Documents` and `Desktop` are synced to OneDrive). Syncing the thousands of small files in `.venv` makes everything slow and breaks things.

### 1. GitHub: account and invitation

Make a free account at [github.com](https://github.com) if you don't have one, and send Michael your username. He'll invite you to this repository. Accept the email invitation (it expires after a week).
**Check:** you can see the repository on github.com while signed in.

### 2. VS Code

Download from [code.visualstudio.com/download](https://code.visualstudio.com/download) (Windows, *User Installer x64*). In the installer, keep **Add to PATH** ticked and tick the two **"Open with Code"** options.
**Check:** open VS Code and press `Ctrl+Shift+P`. The Command Palette appears.

### 3. uv: Python and libraries, managed for you

Open **PowerShell** (Start menu → type "PowerShell") and paste:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

(Or: `winget install --id=astral-sh.uv -e`.) Then close PowerShell and open a new one, so it finds `uv`.
uv installs the right Python (3.11) and the exact libraries this repo needs into a private folder, `.venv`. You never install Python yourself. [uv docs: working on projects](https://docs.astral.sh/uv/guides/projects/)
**Check:** `uv --version` prints a version number.

### 4. Git for Windows

Download from [git-scm.com/install/windows](https://git-scm.com/install/windows) (*Git for Windows/x64 Setup*). The defaults are fine, with one exception: at **"Choosing the default editor used by Git"**, pick **Use Visual Studio Code as Git's default editor**. Then tell Git who you are (use the email of your GitHub account):

```powershell
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

If VS Code was open while you installed Git, restart it so it finds Git.
**Check:** `git --version` prints a version number.

### 5. Get the repository onto your laptop

1. In VS Code: `Ctrl+Shift+P` → **Git: Clone** → **Clone from GitHub** → sign in to GitHub in the browser when asked → pick **Matthew_Summer_Bootcamp** → choose your `Code` folder → **Open**.
2. "Do you trust the authors of the files in this folder?" → **Yes, I trust the authors**.
3. A pop-up offers this repo's **recommended extensions** → **Install All**. (Missing it? Extensions panel → type `@recommended`.) They're listed in [`.vscode/extensions.json`](.vscode/extensions.json): Python, Ruff, Claude Code, GitHub Pull Requests, and Mermaid diagrams in the Markdown preview.

**Check:** the Explorer (`Ctrl+Shift+E`) shows `00_Foundations` … `07_Capstone`.

### 6. Build the environment and switch on the Git hook

Open VS Code's terminal (`` Ctrl+` ``) and run:

```powershell
uv sync
git config core.hooksPath .githooks
```

- `uv sync` downloads Python 3.11 and every library listed in [`pyproject.toml`](pyproject.toml) into `.venv`. The first time takes a few minutes (OpenCV and MediaPipe are big). It also writes `uv.lock` if it doesn't exist yet. Run it again after every `git pull`.
- The second line switches on the repo's [Git hook](.githooks/pre-commit). It redraws the [repository map](#repository-map) at the bottom of this README every time you commit.
- Open any `.py` file. If VS Code asks for a Python interpreter, choose the one in **`.venv`** (also: `Ctrl+Shift+P` → **Python: Select Interpreter**).

**Check:** `uv run python 00_Foundations/demo/hello_repo.py` prints a short tour of the repo.

### 7. Claude Code

You need a Claude account with a paid plan (Pro, Max, Team or Enterprise) or a Claude Console account. Agree with Michael which one you'll use.

1. The **Claude Code** extension (by Anthropic) was installed in step 5. Otherwise, search for it in Extensions.
2. Open any file, click the **Spark icon** at the top right of the editor (or **✻ Claude Code** in the status bar, bottom right), click **Sign in**, and finish in the browser.
3. *Optional:* to also run `claude` in the terminal, install the command-line version in PowerShell: `irm https://claude.ai/install.ps1 | iex`.

**Check:** ask it *"What is this repository for?"*. It should answer from [`CLAUDE.md`](CLAUDE.md). Then read [02_Claude](02_Claude/README.md) and do the [Claude Code 101](https://academy.claude.com/courses/claude-code-101) course on Claude Academy (about 1.5 hours). Docs: [Claude Code in VS Code](https://code.claude.com/docs/en/vs-code).

### 8. conda (Miniforge): install now, use later

This repo runs on **uv**. But many research tools, tutorials and labs use **conda** environments instead ("`conda install …`"), so it's worth having and recognising. Install **Miniforge**, the free community edition: [github.com/conda-forge/miniforge](https://github.com/conda-forge/miniforge) → the Windows installer → *Just Me*, defaults. Use it from the **Miniforge Prompt** in the Start menu (you don't need `conda init`).

```powershell
conda create -n try-conda python=3.11 numpy     # make an environment
conda activate try-conda
python -c "import numpy; print(numpy.__version__)"
conda deactivate
conda env remove -n try-conda                    # and throw it away
```

| | uv (this repo) | conda |
|---|---|---|
| environment lives | in the project (`.venv`) | centrally, by name (`try-conda`) |
| recipe | `pyproject.toml` + `uv.lock` | `environment.yml` |
| run something | `uv run python file.py` | `conda activate name`, then `python file.py` |

**Check:** `conda --version` in the Miniforge Prompt.

### 9. TouchDesigner

Download from [derivative.ca/download](https://derivative.ca/download) and install. On first start, sign in with a (free) Derivative account and choose a **Non-Commercial** licence. Details in [04_Interaction_TouchDesigner](04_Interaction_TouchDesigner/README.md#install-and-licence).
**Check:** in TouchDesigner, press `Tab` in the network: the operator menu opens.

### 10. Arduino IDE 2

Download from [arduino.cc/en/software](https://www.arduino.cc/en/software) and install (allow the USB drivers if asked). Plug in your board with a USB **data** cable.
**Check:** `uv run python tools/list_serial_ports.py` lists your board. No board found? See the tips in [05_Output_Arduino](05_Output_Arduino/README.md#software-and-documentation).

### 11. Rhino 8 (+ COMPAS)

Install Rhino 8 with your licence from [rhino3d.com/download](https://www.rhino3d.com/download/). COMPAS needs no setup now: the first script you run in Rhino with a `# r: compas` line installs it ([01_Python](01_Python/README.md)).
**Check:** Rhino opens; the command `ScriptEditor` opens Rhino's Python editor.

### 12. Check everything

```powershell
uv run python tools/check_setup.py
uv run python tools/check_setup.py --camera     # also tries your webcam
```

Read any `[FAIL]` lines first. Each one says how to fix it. Paste the summary line into [`logbook/week-00.md`](logbook/week-00.md).

<details>
<summary><b>Troubleshooting setup</b></summary>

| Problem | Fix |
|---|---|
| `uv`, `git` or `code` *"is not recognized"* | Close **all** VS Code windows and terminals and reopen them, so they see the new PATH. Still not? Sign out of Windows and back in. |
| *"running scripts is disabled on this system"* | Use the uv command exactly as above (it includes `-ExecutionPolicy ByPass`). You never need to "activate" `.venv`: `uv run` does it for you. |
| `uv sync` fails | Check the internet connection and run it again. Still failing? Copy the error into Claude and ask what it means. |
| the webcam doesn't open | *Windows Settings → Privacy & security → Camera*: allow desktop apps. Close Teams, Zoom or anything else using the camera. |
| VS Code shows a different Python | `Ctrl+Shift+P` → **Python: Select Interpreter** → `.venv`. |
| everything is slow, or strange file errors | Is the repo inside OneDrive? Move it to `C:\Users\<you>\Code\`. |

</details>

---

## First day

1. Read this README to the end, especially the [roadmap](#roadmap).
2. Open [`CLAUDE.md`](CLAUDE.md): that's how your assistant is briefed about you. Skim it.
3. Open the Claude panel and type `/today`.
4. Do **[your first branch, commit and pull request](00_Foundations/demo/first_pull_request.md)** (about 20 minutes). Your first PR is your setup logbook entry.
5. Start [00_Foundations](00_Foundations/README.md) with the 10-minute VS Code tour.

## How to work here

### The weekly rhythm

| When | What |
|---|---|
| **Start of the week** | `git switch main` → `git pull` → `uv sync` → new branch `week-NN` → `/today` in Claude |
| **During the week** | work through the week's roadmap tasks. Commit small and often. `/hint` when stuck, `/check` to run tests. |
| **End of the week** | logbook entry (`/logbook`) → `/review` → push → open a pull request (the template asks a few questions) |
| **Weekend** | Michael reviews. You answer the comments, then merge. |

### Five habits

1. **Never work directly on `main`.** One branch per week.
2. **Commit every time something works,** with a message saying what now works.
3. **Let the tests referee:** `uv run pytest 01_Python` (or any module).
4. **Ask Claude for hints, not answers,** and never keep code you can't explain.
5. **Write it down:** a logbook entry every week. It's the evidence of your process.

---

## Roadmap

Planned for **15–20 hours a week from Monday 7 December 2026**, with a lighter fortnight over Christmas and New Year. Dates are a guide, not a contract. If a week runs over, finish its **core** tasks and come back to the **stretch** goals later. Paths are modules (`01` = `01_Python`); `ex03` = exercise 3.

```mermaid
gantt
  title Bootcamp roadmap, summer 2026-27
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  section Foundations
  Setup and first PR (week 0)          :w0, 2026-11-30, 7d
  Foundations and Python basics        :w1, 2026-12-07, 7d
  Python classes + COMPAS + Grasshopper :w2, 2026-12-14, 7d
  section Holidays (light)
  Readings + TouchDesigner course      :h1, 2026-12-21, 14d
  section Interaction
  Computer vision                      :w3, 2027-01-04, 7d
  Camera to TouchDesigner              :w4, 2027-01-11, 7d
  Arduino + sound                      :w5, 2027-01-18, 7d
  The full chain                       :w6, 2027-01-25, 7d
  section Capstone
  Proposal + first loop                :w7, 2027-02-01, 7d
  Refine + document + crit             :w8, 2027-02-08, 7d
  section Thesis
  Buffer, then the thesis starts       :b1, 2027-02-15, 2027-03-01
```

| Week | Dates | Focus | Core | Stretch | Done when |
|---|---|---|---|---|---|
| **0** | by Sun 6 Dec | **Setup** | [setup](#setup-windows-step-by-step) steps 1–12 · `00` demo + ex01–02: [your first commit and pull request](00_Foundations/demo/first_pull_request.md) | [Claude Code 101](https://academy.claude.com/courses/claude-code-101) | `check_setup.py` has no `[FAIL]`; PR #1 merged |
| **1** | 7–13 Dec | **Foundations + Python basics** | `00` ex03–05 (Markdown, uv, a merge conflict) · `01` ex01–03 · `02` ex01–02 | *Automate the Boring Stuff*, chapters on files ([01_Python](01_Python/README.md)) | `uv run pytest 01_Python` passes for ex01–03 |
| **2** | 14–20 Dec | **Python: classes → COMPAS → Grasshopper** | `01` demo: the parametric auditorium (read, run, change) · `01` ex04–07 | install TouchDesigner; first videos of the 100 Series | all `01` tests pass; your canopy in Rhino, screenshot in the logbook |
| 🎄 | 21 Dec – 3 Jan | **Holidays: light (≈5 h/week)** | `06`: Levin (2006) + one more reading, two precedents · `04` ex01 Part A: the official TouchDesigner course | `05` ex01 (blink your name) if the kit is with you | 4 notes in `06_References/notes/`; one logbook entry for both weeks |
| **3** | 4–10 Jan | **Computer vision** | `03` ex01–03 (camera, colour, motion) · `04` ex01 Part B (breathing room) · `02` ex04 (spot the bug) | change the presence demo's settings and observe | `03` ex02–03 tests pass; `ex01_fundamentals.toe` committed |
| **4** | 11–17 Jan | **Camera → TouchDesigner** | `03` ex04–05 (OSC, hand pinch) · `04` demo Parts A–C · `04` ex03 · `02` ex03 (plan mode) | `04` ex03 step 6: TouchDesigner talks back over OSC | your hand moves the circle; screen recording in the logbook |
| **5** | 18–24 Jan | **Arduino + sound** | `05` ex01–05 (blink → fade → knob → servo → distance) · `04` ex02 (audio-reactive) | `05` ex04 TODO 3: the idle sweep | each sketch's "done when"; visuals react to sound |
| **6** | 25–31 Jan (Mon 26: Australia Day) | **The full chain** | `05` demo (serial bridge) + ex06 · `04` demo Parts D–E · `04` ex04 (louvre) · `04` ex05 (cue system) | `04` ex06 (projection mapping) · `05` ex07 (LED strip) | the louvre reacts to people; a three-cue show recorded |
| **7** | 1–7 Feb | **Capstone: proposal + first loop** | `07` proposal (PR, agreed with Michael) · the ugliest version that works, end to end · `06` position statement | | proposal merged; the full chain runs once |
| **8** | 8–14 Feb | **Capstone: refine, document, present** | test with two people · video · project README · `02` ex05 (your own `/crit` skill + your thesis repo's `CLAUDE.md`) · **the crit** | | crit done 🎉 |
| | 15 Feb – early Mar | **Buffer** | rest · catch up on stretch goals · set up your thesis repository | | ready for day 1 of the thesis |

---

## Conventions

The rules every script, sketch and TouchDesigner project in this repo follows (more detail in [`CLAUDE.md`](CLAUDE.md)):

| Thing | Convention |
|---|---|
| Python | always through uv: `uv sync`, `uv run python …`, `uv run pytest …`, `uv add <library>`. Python **3.11**; code meant for Rhino stays **3.9**-compatible. |
| OSC (Python → TouchDesigner) | `127.0.0.1:7000`; TouchDesigner → Python on `7001`. Flat lower-case addresses (`/hand_x`), values **0..1**, **y up**. |
| Serial (computer ↔ Arduino) | **115200** baud, one line per message: `KEY,VALUE`. `L` LED 0–255 · `S` servo 0–180 · `N` strip 0–100 · `P` pot 0–1023 · `D` distance cm (−1 = nothing) · `READY` |
| Git | a branch per week (`week-03`), small commits with clear messages, a pull request every Friday |
| TouchDesigner | Python in `scripts/*.py` linked to DATs (File + Sync to File); no `Backup/` in Git |
| Media | no video in Git; screenshots and GIFs under 5 MB in a `media/` folder; no people without their consent |

## Getting help

1. **The module's README**, then the official docs it links to.
2. **Claude Code:** `/hint <exercise>` for a graded hint, `/check` to explain test results, or just ask *"explain this line"*.
3. **Michael:** comment on your pull request, or open an **Issue** on GitHub (*Issues → New issue*) for anything bigger.
4. **Error messages are information.** Read the last line first, then search it, or paste it to Claude.

---

## Repository map

Drawn by [`tools/update_structure.py`](tools/update_structure.py) from the files in Git, and redrawn automatically by the [Git hook](.githooks/pre-commit) on every commit. **Don't edit it by hand.** GitHub checks that it's current on every pull request.

<!-- REPO-MAP:START - generated by tools/update_structure.py, do not edit by hand -->
```text
Matthew_Summer_Bootcamp/
├── .claude/                        Claude Code skills (slash commands) for this bootcamp
│   └── skills/
├── .githooks/                      Git hook that refreshes this map on every commit
├── .github/                        pull-request template and automatic checks
│   └── workflows/
├── .vscode/                        VS Code settings and recommended extensions
├── 00_Foundations/                 How to work: VS Code, the terminal, Git and GitHub, and uv environments
│   ├── demo/
│   ├── exercises/
│   └── template/
├── 01_Python/                      Python for architects: basics → classes → COMPAS → Grasshopper → Rhino
│   ├── demo/
│   ├── exercises/
│   └── template/
├── 02_Claude/                      Using Claude Code in VS Code as a tutor and pair-programmer, without letting it think for you
│   ├── demo/
│   ├── exercises/
│   └── template/
├── 03_Input_OpenCV/                The senses: camera → OpenCV / MediaPipe → numbers → OSC to TouchDesigner
│   ├── demo/
│   ├── exercises/
│   └── template/
├── 04_Interaction_TouchDesigner/   The brain: TouchDesigner takes sensor numbers in, decides what happens, and drives visuals, sound and hardware
│   ├── demo/
│   ├── exercises/
│   └── template/
├── 05_Output_Arduino/              The hands: an Arduino turns numbers into light and motion (LEDs, servos) and reads physical sensors
│   ├── demo/
│   ├── exercises/
│   └── template/
├── 06_References/                  The thinking behind the making: readings, precedents, artists and studios
│   ├── demo/
│   ├── exercises/
│   ├── notes/
│   └── template/
├── 07_Capstone/                    Weeks 7–8: one integrated prototype (sense → decide → respond), documented like a real project
│   └── template/
├── logbook/                        Matthew's weekly record of the process: what was tried, what broke, what was learned
├── src/                            our own small Python library, imported as `bootcamp`
│   └── bootcamp/
├── tests/                          repo-health tests, run with `uv run pytest`
├── tools/                          Helper scripts: setup check, OSC monitor and test sender, serial port finder, README map updater
├── .gitattributes                  how Git treats line endings and binary files
├── .gitignore                      files Git must never track
├── .python-version                 which Python uv uses (3.11, same as TouchDesigner)
├── CLAUDE.md                       briefing Claude Code reads at the start of every session
├── pyproject.toml                  project recipe: Python version + libraries (managed by uv)
└── README.md                       start here
```

<details>
<summary>Show every file (132 files)</summary>

```text
Matthew_Summer_Bootcamp/
├── .claude/
│   └── skills/
│       ├── check/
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
│   └── pre-commit
├── .github/
│   ├── workflows/
│   │   └── checks.yml
│   └── pull_request_template.md
├── .vscode/
│   ├── extensions.json
│   └── settings.json
├── 00_Foundations/
│   ├── demo/
│   │   ├── first_pull_request.md
│   │   └── hello_repo.py
│   ├── exercises/
│   │   ├── ex01_first_commit.md
│   │   ├── ex02_branch_and_pull_request.md
│   │   ├── ex03_markdown.md
│   │   ├── ex04_uv_add_a_library.md
│   │   ├── ex05_merge_conflict.md
│   │   └── README.md
│   ├── template/
│   │   └── PROJECT_README_TEMPLATE.md
│   └── README.md
├── 01_Python/
│   ├── demo/
│   │   ├── auditorium.py
│   │   ├── gh_auditorium.py
│   │   ├── README.md
│   │   └── run_demo.py
│   ├── exercises/
│   │   ├── tests/
│   │   │   ├── test_ex01_facade_grid.py
│   │   │   ├── test_ex02_stairs.py
│   │   │   ├── test_ex03_room_acoustics.py
│   │   │   ├── test_ex04_power_budget.py
│   │   │   ├── test_ex05_files_json.py
│   │   │   └── test_ex06_compas_geometry.py
│   │   ├── ex01_facade_grid.py
│   │   ├── ex02_stairs.py
│   │   ├── ex03_room_acoustics.py
│   │   ├── ex04_power_budget.py
│   │   ├── ex05_files_json.py
│   │   ├── ex06_compas_geometry.py
│   │   ├── ex07_grasshopper.md
│   │   ├── gh_canopy.py
│   │   └── README.md
│   ├── template/
│   │   ├── class_template.py
│   │   ├── gh_component_template.py
│   │   └── script_template.py
│   └── README.md
├── 02_Claude/
│   ├── demo/
│   │   ├── example_session.md
│   │   └── README.md
│   ├── exercises/
│   │   ├── tests/
│   │   │   └── test_spot_the_bug.py
│   │   ├── ex01_repo_tour.md
│   │   ├── ex02_hint_ladder.md
│   │   ├── ex03_plan_mode.md
│   │   ├── ex04_spot_the_bug.md
│   │   ├── ex05_write_your_own_skill.md
│   │   ├── README.md
│   │   └── spot_the_bug.py
│   ├── template/
│   │   ├── CLAUDE_TEMPLATE.md
│   │   ├── prompt_templates.md
│   │   └── SKILL_TEMPLATE.md
│   └── README.md
├── 03_Input_OpenCV/
│   ├── demo/
│   │   ├── hands_to_osc.py
│   │   ├── presence_to_osc.py
│   │   └── README.md
│   ├── exercises/
│   │   ├── tests/
│   │   │   ├── test_ex02_colour_tracking.py
│   │   │   ├── test_ex03_motion_detection.py
│   │   │   ├── test_ex04_send_osc.py
│   │   │   └── test_ex05_hand_pinch.py
│   │   ├── ex01_camera_basics.py
│   │   ├── ex02_colour_tracking.py
│   │   ├── ex03_motion_detection.py
│   │   ├── ex04_send_osc.py
│   │   ├── ex05_hand_pinch.py
│   │   └── README.md
│   ├── template/
│   │   └── camera_loop_template.py
│   └── README.md
├── 04_Interaction_TouchDesigner/
│   ├── demo/
│   │   ├── scripts/
│   │   │   ├── serial_in_callbacks.py
│   │   │   └── serial_out_chopexec.py
│   │   └── README.md
│   ├── exercises/
│   │   ├── ex01_fundamentals.md
│   │   ├── ex02_audio_reactive.md
│   │   ├── ex03_osc_from_python.md
│   │   ├── ex04_serial_to_arduino.md
│   │   ├── ex05_cue_system.md
│   │   ├── ex06_projection_mapping.md
│   │   └── README.md
│   ├── template/
│   │   ├── scripts/
│   │   │   ├── chopexec_template.py
│   │   │   └── extension_template.py
│   │   └── README.md
│   └── README.md
├── 05_Output_Arduino/
│   ├── demo/
│   │   ├── serial_bridge/
│   │   │   └── serial_bridge.ino
│   │   ├── README.md
│   │   └── send_from_python.py
│   ├── exercises/
│   │   ├── ex01_blink_morse/
│   │   │   └── ex01_blink_morse.ino
│   │   ├── ex02_fade/
│   │   │   └── ex02_fade.ino
│   │   ├── ex03_potentiometer/
│   │   │   └── ex03_potentiometer.ino
│   │   ├── ex04_servo/
│   │   │   └── ex04_servo.ino
│   │   ├── ex05_distance_sensor/
│   │   │   └── ex05_distance_sensor.ino
│   │   ├── ex07_led_strip/
│   │   │   └── ex07_led_strip.ino
│   │   ├── ex06_python_to_arduino.md
│   │   └── README.md
│   ├── template/
│   │   └── sketch_template/
│   │       └── sketch_template.ino
│   └── README.md
├── 06_References/
│   ├── demo/
│   │   └── precedent_example_pulse_room.md
│   ├── exercises/
│   │   └── README.md
│   ├── notes/
│   │   └── README.md
│   ├── template/
│   │   ├── precedent_template.md
│   │   └── reading_note_template.md
│   └── README.md
├── 07_Capstone/
│   ├── template/
│   │   └── CAPSTONE_README_TEMPLATE.md
│   └── README.md
├── logbook/
│   ├── README.md
│   ├── TEMPLATE.md
│   └── week-00.md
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
│   ├── test_update_structure.py
│   └── test_vision_demos.py
├── tools/
│   ├── check_setup.py
│   ├── list_serial_ports.py
│   ├── osc_monitor.py
│   ├── osc_test_sender.py
│   ├── README.md
│   └── update_structure.py
├── .gitattributes
├── .gitignore
├── .python-version
├── CLAUDE.md
├── pyproject.toml
└── README.md
```

</details>
<!-- REPO-MAP:END -->

---

## For Michael

Maintainer notes:

- **Before Matthew starts:** run `uv sync` once on your machine and commit the `uv.lock` it creates, so you both use the same library versions (otherwise his first `uv sync` creates it, and the first PR includes it).
- **Collaborator:** *Settings → Collaborators → Add people* → Matthew (write access).
- **Protect `main`** (recommended): *Settings → Branches* (or *Rules → Rulesets*) → require a pull request before merging, and the `repo-health` status check. Matthew then can't push to `main` by accident.
- **CI** ([`.github/workflows/checks.yml`](.github/workflows/checks.yml)) checks only the README map and that every Python file parses. The exercise tests aren't run in CI, because they're meant to fail until Matthew solves them. The PR template asks him to paste his test results instead.
- **Untested here:** the TouchDesigner build guide and the Arduino sketches were written against the official docs but not run on real hardware or in TouchDesigner. The first time through, treat them as a draft, and fix anything that differs in a PR. That's good practice for him too.
