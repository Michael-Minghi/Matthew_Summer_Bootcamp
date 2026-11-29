# 01 · Python: from scripts to classes to Rhino

> Python for architects: basics → classes → COMPAS → Grasshopper → Rhino

**Why this matters for your thesis.** Python is the language that connects everything in this bootcamp. It reads the camera (`03_Input_OpenCV`), it is the scripting language inside TouchDesigner (`04`), it talks to the Arduino (`05`), and it runs inside Rhino and Grasshopper. Learn it once and you can script all of them.

This module follows the way computational design is done at ETH Zurich and in many research labs:

```mermaid
flowchart LR
  A["Plain Python<br/>logic + classes<br/>(VS Code, tested)"] --> B["A library<br/>COMPAS geometry"] --> C["Grasshopper<br/>Python 3 component<br/>(sliders in)"] --> D["Rhino<br/>geometry out"]
```

The important habit: **the design logic lives in normal `.py` files** that you edit in VS Code, version with Git and check with tests. Grasshopper only *calls* that code. You get parametric sliders without hiding your logic inside a canvas.

## Software

| What | Get it | Learn it |
|---|---|---|
| **Python 3.11** | installed for you by uv (see main README) | [official tutorial](https://docs.python.org/3/tutorial/) |
| **COMPAS** (computational framework, ETH Zurich) | already in this repo's environment (`uv sync`); in Rhino via `# r: compas` | [COMPAS docs](https://compas.dev/compas/latest/) · [COMPAS in Rhino 8](https://compas.dev/compas/latest/userguide/cad.rhino8.html) |
| **Rhino 8 + Grasshopper** | your licence ([downloads](https://www.rhino3d.com/download/)) | [Rhino scripting guides](https://developer.rhino3d.com/guides/scripting/) · [Grasshopper Script component](https://developer.rhino3d.com/guides/scripting/scripting-component/) · [Grasshopper Python](https://developer.rhino3d.com/guides/scripting/scripting-gh-python) |

**Good to know about Rhino 8:** it has its own Python (version 3.9), separate from this repo's Python 3.11. So code that should run in Rhino must stick to Python 3.9 features. The demo and exercise 6 do this, and their docstrings say so. To use a library from PyPI inside Rhino, put a comment like `# r: compas` at the top of the script and Rhino installs it the first time it runs.

## Learn Python from scratch (pick one, work through it alongside the exercises)

- [The official Python tutorial](https://docs.python.org/3/tutorial/): sections 3–9 cover everything in the exercises.
- [*Automate the Boring Stuff with Python*](https://automatetheboringstuff.com/3e) (3rd edition) by Al Sweigart, free to read online. Practical and friendly.
- [*Think Python*](https://allendowney.github.io/ThinkPython/) (3rd edition) by Allen B. Downey, free online. More "how to think like a programmer".
- The *Rhino.Python 101* primer, in the [Rhino developer guides](https://developer.rhino3d.com/guides/): Python taught through Rhino geometry.

## The ideas, in order

| Exercise | Topic | Python idea | Architecture idea |
|---|---|---|---|
| [ex01](exercises/ex01_facade_grid.py) | facade grid | variables, lists, loops | panel layouts |
| [ex02](exercises/ex02_stairs.py) | stair designer | functions, if/else | Blondel's rule |
| [ex03](exercises/ex03_room_acoustics.py) | room acoustics | classes, objects in objects | Sabine's reverberation time |
| [ex04](exercises/ex04_power_budget.py) | installation power budget | inheritance | sizing power for LEDs and motors |
| [ex05](exercises/ex05_files_json.py) | saving designs | files, JSON, CSV | sharing data with other tools |
| [ex06](exercises/ex06_compas_geometry.py) | folded canopy | using a library (COMPAS) | geometry objects and transformations |
| [ex07](exercises/ex07_grasshopper.md) | canopy in Grasshopper | your module inside Rhino 8 | parametric control with sliders |

Check any exercise: `uv run pytest modules/01_Python` (all of them) or `uv run pytest modules/01_Python/exercises/tests/test_ex02_stairs.py` (one). In VS Code, the **Testing** panel (beaker icon) does the same with clicks.

## In this folder

| Folder | What's inside |
|---|---|
| [`demo/`](demo/) | **A parametric auditorium**: sightlines (C-value method) and acoustics (Sabine), as classes. `run_demo.py` draws the section; `gh_auditorium.py` puts it in Grasshopper. Read [`demo/README.md`](demo/README.md). |
| [`template/`](template/) | `script_template.py` (the shape of a good script) · `class_template.py` (dataclasses, composition, inheritance) · `gh_component_template.py` (a Grasshopper component that imports your code) |
| [`exercises/`](exercises/) | seven exercises with tests (`exercises/tests/`) |
