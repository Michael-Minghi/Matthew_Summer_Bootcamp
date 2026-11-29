# CLAUDE.md: <project name>

<!-- Template for your THESIS repository. Copy to the root of that repo as CLAUDE.md
     and fill it in. Keep it short (under ~200 lines) and concrete. Claude reads it at the
     start of every session. Delete the comments when you're done. -->

## The project

<Two or three sentences: what the thesis/installation is, where it will be shown, and by when.>

## Who I am and how I want help

- I'm Matthew, an M.Arch student at the University of Melbourne. Comfortable with: <Python basics, OpenCV, TouchDesigner, Arduino>. Still learning: <...>.
- Explain the why, briefly. Offer a plan before multi-file changes. <Tutor or collaborator? Your call. Say which.>
- Things you can't see (TouchDesigner, hardware, Rhino): ask me what I observe.

## How it works

```text
<input>  --(OSC 127.0.0.1:7000)-->  <TouchDesigner>  --(serial 115200)-->  <Arduino>
```

| Part | Where | Notes |
|---|---|---|
| Input | `input/` | <e.g. MediaPipe pose → OSC> |
| Brain | `touchdesigner/` | <.toe + scripts/ synced to Text DATs> |
| Output | `arduino/` | <sketch, wiring.md> |
| Design | `design/` | <Rhino/Grasshopper, COMPAS code> |

## Commands

```text
uv sync
uv run python input/<script>.py
uv run pytest
```

## Conventions

- <OSC addresses and ranges, the serial protocol, units (metres), naming>
- <What must never be committed: videos, Backup/, ...>
- <Python version constraints, e.g. code for Rhino stays Python 3.9-compatible>

## Current focus

<What I'm working on this week. Update it often - or put it in CLAUDE.local.md.>
