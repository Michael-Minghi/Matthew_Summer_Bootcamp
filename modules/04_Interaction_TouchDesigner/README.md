# 04 · Interaction: TouchDesigner, the brain

> The brain: TouchDesigner takes sensor numbers in, decides what happens, and drives visuals, sound and hardware

**Why this matters for your thesis.** TouchDesigner is a real-time visual programming environment, widely used for live visuals, projection mapping, stage shows and interactive installations. In this bootcamp it's the **brain** in the middle. Numbers come in from the camera (module 03) and the Arduino's sensors (05). TouchDesigner decides what they mean: *someone entered → scene 2*, *louder → brighter*. Then it drives the outputs: projection, sound, LEDs and motors. You can change all of this while it runs, which is exactly what you want in a crit or a rehearsal.

```mermaid
flowchart LR
  osc["OSC In CHOP<br/>from Python (port 7000)"] --> clean["Select → Lag → Math → Null<br/>tidy the numbers"]
  serialin["Serial DAT<br/>from Arduino (D, P)"] --> clean
  clean --> logic["logic<br/>cues, thresholds, timers"]
  logic --> visuals["TOPs<br/>visuals → projector"]
  logic --> serialout["Serial DAT<br/>to Arduino (L, S, N)"]
```

## Install and licence

| | |
|---|---|
| Download | [derivative.ca/download](https://derivative.ca/download): the current official 2025 build for Windows 10/11 |
| Licence | Make a free account, then use a **Non-Commercial** key ([product page](https://derivative.ca/product/touchdesigner-non-commercial/77)). Every account starts with 10. It's fully featured for learning, but output resolution is capped at **1280 × 1280**. |
| For the thesis show | If you need higher resolution (a 1080p projector), an [Educational licence](https://derivative.ca/product/touchdesigner-educational/35) is from $300 USD. Ask your faculty first: they may have licences. Comparison: [Licensing](https://derivative.ca/UserGuide/Licensing). |
| Documentation | [docs.derivative.ca](https://docs.derivative.ca/): one page per operator, with every parameter |

## The ideas in five minutes

- **Operators** ("ops") are the nodes. You wire them left → right and they *cook* (recalculate) every frame, about 60 times per second. Press `Tab` in the network to add one.
- **Families**, each for one kind of data:

| Family | Carries | Examples you'll use |
|---|---|---|
| **TOP** | images and video (textures) | Circle, Noise, Level, Over, Switch, Movie File In |
| **CHOP** | numbers, usually changing over time (*channels*) | OSC In, Select, Lag, Math, Null, LFO, Audio Device In |
| **DAT** | text, tables and Python | Text, Table, Serial, CHOP Execute |
| **SOP** | 3D geometry | Box, Grid, Sphere |
| **COMP** | containers and 3D/UI objects | Base, Container, Geometry, Camera, Window |
| **MAT** | materials for 3D | Phong, Constant |

- **Parameters** are each operator's settings (the panel at the top right). Hover over one to see its **Python name** (for example `centerx`). That's what you type in scripts.
- **Expressions**: any parameter can be a line of Python instead of a fixed number. Hover over it, press the **+**, then click the **blue** box. Example: `op('null_hand')['hand_x']` makes the parameter follow a channel live.
- **Null at the end of every chain.** Point everything at a Null (`null_hand`), never at the operator before it. Then you can rebuild everything upstream without breaking any references.
- **Perform mode** (`F1`; `Esc` to go back) shows only the output, the way the audience sees it.

## Learning path

1. **The official [100 Series: TouchDesigner Fundamentals](https://learn.derivative.ca/courses/100-fundamentals/)** on learn.derivative.ca. Free videos plus exercises, from zero. Do them first: they're the holiday weeks' tasks (T2, T3). More courses: [all courses](https://learn.derivative.ca/all-courses/).
2. **[Learning TouchDesigner](https://docs.derivative.ca/Learning_TouchDesigner)**: Derivative's own list of tutorials and resources.
3. **Bileam Tschepe ("elekktronaut")**: clear, beautiful tutorials, many featured on [derivative.ca](https://derivative.ca/tags/elekktronaut).
4. **[Interactive & Immersive HQ beginner course](https://iihq.tv/beginnercourse)**: a beginner crash course from a company that trains TouchDesigner professionals.
5. **[MediaPipe TouchDesigner plugin](https://github.com/torinmb/mediapipe-touchdesigner)**: hand, face and body tracking *inside* TouchDesigner (see the note in [03_Input_OpenCV](../03_Input_OpenCV/README.md)).

> [!TIP]
> When a tutorial uses an operator you don't know, open its docs page (`docs.derivative.ca/<Name>_CHOP`, for example [Lag CHOP](https://docs.derivative.ca/Lag_CHOP)) or ask Claude. Claude can't see your network, so describe it: "OSC In → Select → Lag → Null; the Null shows no channels".

## TouchDesigner and Git: how this repo does it

A `.toe` project file is **binary**: Git stores it, but can't show what changed inside. So:

1. **Python lives in `.py` files** next to the `.toe` (in `scripts/`). Each is linked to a DAT: on the DAT's **File** page, set **File** to `scripts/name.py` and **Sync to File** to On. Edit the file in VS Code: TouchDesigner reloads it when you save, and Git shows every change line by line.
2. **One file name.** In *Edit → Preferences*, turn **off** *Increment Filename on Save* and *Create Link Filename on Save*. Otherwise every save makes `project.1.toe`, `project.2.toe`, and so on.
3. **Never commit `Backup/` or `CrashAutoSave` files.** They're already in `.gitignore`.
4. **VS Code as TouchDesigner's text editor:** *Edit → Preferences → DATs → Text Editor*: point it at `Code.exe` (usually `C:\Users\<you>\AppData\Local\Programs\Microsoft VS Code\Code.exe`).
5. **Bigger projects:** save reusable parts as `.tox` components. See Derivative's tutorial [GitHub and external toxes](https://derivative.ca/community-post/tutorial/github-external-toxes/61020).
6. **Commit after every working step,** with a message saying what now works ("Hand position moves the circle").

VS Code underlines `op`, `me` and `debug` in these scripts. They only exist inside TouchDesigner, so that's expected.

## Bootcamp conventions inside TouchDesigner

| | |
|---|---|
| OSC from Python | OSC In CHOP, Network Port **7000**. `/hand_x` arrives as channel `hand_x`. |
| Serial to/from Arduino | one Serial DAT called `serial1`: Baud Rate **115200**, Row/Callback Format **One Per Line** |
| Names | `null_*` for the end of each chain (`null_hand`, `null_to_arduino`), `out_*` for final images (`out_visual`) |
| Scripts | `scripts/*.py`, linked with File + Sync to File |

**Why the camera code stays in Python** (and not inside TouchDesigner): a separate process is easier to debug, can use any library, and if it crashes the show keeps running. TouchDesigner's own Python is 3.11, the same as this repo's.

## In this folder

| Folder | What's inside |
|---|---|
| [`demo/`](demo/) | **Build guide** ([`demo/README.md`](demo/README.md)) for `bootcamp_demo.toe`: hand → circle → Arduino, in five parts. Includes the two scripts it uses, in [`demo/scripts/`](demo/scripts/). |
| [`template/`](template/) | [`README.md`](template/README.md): how to lay out a TouchDesigner project · [`scripts/chopexec_template.py`](template/scripts/chopexec_template.py) · [`scripts/extension_template.py`](template/scripts/extension_template.py) (a Python class inside TouchDesigner) |
| [`exercises/`](exercises/) | six exercises: fundamentals, audio-reactive, OSC from Python, serial to Arduino, a cue system, projection mapping |
