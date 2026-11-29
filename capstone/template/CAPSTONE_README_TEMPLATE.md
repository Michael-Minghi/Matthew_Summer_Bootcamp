# <Project title>

<!-- Copy this file to capstone/project/README.md. Fill in the top half (to "Parts") as
     your PROPOSAL in week 9 (task X1), and the rest by the end of week 10. -->

*<One sentence a visitor would understand: what happens when you walk in?>*

<!-- A hero image or GIF (< 5 MB) in project/media/:  ![The prototype in use](media/hero.gif) -->

## Concept

<Three to five sentences: the spatial idea, who it's for, which flavour (threshold / stage / listening room / your own) and why. Link one or two precedents from modules/06_References/notes/.>

## How it works

```mermaid
flowchart LR
  input["Input<br/>..."] --> brain["TouchDesigner<br/>..."] --> output["Output<br/>..."]
```

| Part | What | Where in this repo |
|---|---|---|
| Input | <e.g. MediaPipe hand tracking → OSC 7000> | `project/input/...py` |
| Brain | <states, cues, mappings> | `project/project.toe`, `project/scripts/` |
| Output | <e.g. 2 servos + 30-LED strip> | `project/arduino/...` |
| Computation | <what you calculated, and the result> | `project/design/...` |

### States

| State | When | What the visitor sees, hears or feels |
|---|---|---|
| idle | nobody there | <...> |
| <...> | <trigger> | <...> |

## Parts and wiring

| Part | Qty | Pin / connection | Power |
|---|---|---|---|
| <servo SG90> | <2> | <pins 9, 10> | <external 5 V, GND shared> |

**Power budget:** <total current, and the supply you chose (01_Python ex04)>

## Plan

- [ ] proposal agreed with Michael (date)
- [ ] the full chain runs once, with fake data
- [ ] tested with two people who hadn't seen it
- [ ] video, README and logbook done

<!-- ===== Below: fill in during week 10 ===== -->

## How to run it

1. <upload `project/arduino/...ino`>
2. <`uv run python project/input/...py`>
3. <open `project/project.toe`, set the serial port, Perform mode>

## Testing: what happened

<Who tried it, what they did, what confused them, and what you changed as a result.>

## What I learned

- <technical>
- <design>
- <process>

## Next: towards the thesis

<What would you develop further? What question does this prototype raise for your thesis?>

## Credits

<Libraries, tutorials, people, and any code from elsewhere, with links.>
