# Modules

> The material: seven modules, each with a README, a demo, a template and exercises

The [weeks](../weeks/) say *when*; the modules say *what*. Each task in the plan points into one of these folders, and each module's exercise tables name the task that uses them (`V2` is vision task 2).

| Module | Role | Tasks |
|---|---|---|
| [00_Foundations](00_Foundations/) | how to work: VS Code, the terminal, Git and GitHub, uv, Markdown | F1–F6 |
| [01_Python](01_Python/) | design computation: Python → classes → COMPAS → Grasshopper → Rhino | P1–P9 |
| [02_Claude](02_Claude/) | your assistant: using Claude Code well | C1–C6 |
| [03_Input_OpenCV](03_Input_OpenCV/) | the senses: camera → OpenCV / MediaPipe → OSC | V1–V6 |
| [04_Interaction_TouchDesigner](04_Interaction_TouchDesigner/) | the brain: OSC in, logic, visuals, serial out | T1–T12 |
| [05_Output_Arduino](05_Output_Arduino/) | the hands: LEDs, servos and sensors over serial | A1–A9 |
| [06_References](06_References/) | the thinking: readings, precedents, a position | R1–R10 |

## Every module has the same shape

| Folder | What it's for |
|---|---|
| `README.md` | why the module matters for your thesis, the software, and official links |
| `demo/` | something complete that works: read it, run it, change it |
| `template/` | a clean starting point: copy it when you start something of your own |
| `exercises/` | the exercises, in order. Python exercises have tests in `exercises/tests/`: `uv run pytest modules/01_Python` |

The capstone has its own folder, [`capstone/`](../capstone/).
