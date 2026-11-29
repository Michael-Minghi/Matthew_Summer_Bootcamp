# Precedent: *Pulse Room*

*A worked example of [`../template/precedent_template.md`](../template/precedent_template.md), so you can see the depth to aim for. The facts come from the artist's page linked below. The interpretation is ours: argue with it.*

| | |
|---|---|
| **Who** | Rafael Lozano-Hemmer |
| **When, where** | 2006, first shown in Puebla, Mexico. Since then at the Venice Biennale (Mexican Pavilion, 2007), the Museum of Contemporary Art Australia, Sydney (2011–12), MONA, Hobart (2017) and the Hirshhorn Museum, Washington, D.C. (2018–19), among others. |
| **Type** | interactive installation |
| **Source** | [lozano-hemmer.com/pulse_room.php](https://lozano-hemmer.com/pulse_room.php) |

## What happens

A room is filled with up to 300 clear incandescent light bulbs, hanging on cables about three metres up and spread evenly across the space. At one side is an interface with sensors. When you hold it, the bulb nearest to you starts to flash in time with **your heartbeat**. When you let go, all the lights go dark for a moment, and your heartbeat moves one bulb down the line. A new visitor takes the first bulb, pushing everyone's recordings along. The room always shows the heartbeats of its most recent visitors.

## How it works

```mermaid
flowchart LR
  input["Input<br/>heart-rate sensor in a handle"] --> brain["Brain<br/>record each pulse;<br/>a queue of the latest recordings"] --> output["Output<br/>up to 300 bulbs,<br/>each flashing one recorded pulse"]
```

- **Input:** a heart-rate sensor in a hand-held interface: one visitor at a time, and a deliberate act (you choose to hold it).
- **Brain:** essentially a **queue**. Record the newest pulse, put it at the front, shift the others back one bulb, and drop the oldest at the end. (Our reading of the published description; the actual software isn't documented there.)
- **Output:** incandescent bulbs, not LEDs. Their filaments glow up and fade down slowly, so each flash feels soft and organic, almost like breathing.

**Bootcamp translation:** the sensor is like an Arduino analog input (module 05); the queue is a Python `list` with `insert(0, new)` and `pop()` (module 01); the bulbs are dimmed outputs. One way to sketch it: TouchDesigner driving an LED strip, one pixel per visitor.

## Space and body

The work turns something private and invisible, your heartbeat, into something public and spatial. Its scale matters: hundreds of bulbs make the room feel like a crowd, a field of people who aren't there anymore. Time is built into the space. Walking from the interface to the far end of the room is walking back in time through earlier visitors. It's individual (one person holds the interface) and collective (everyone's pulse shares the room).

## Why it matters to me

- *(Matthew: replace this with your own thoughts.)* For example: the input is the body, but the output is architecture-scale. A grid of lights becomes a record of everyone who passed through. That could translate to a foyer, or a stage that "remembers" its performers.
- Sensing is simple; the **mapping** (one pulse = one bulb, with a queue moving through space) is where the design is.

## Questions it raises

- Should an interactive space remember its visitors? For how long? Who owns that memory?
- What if the input were collective (the whole room's movement) rather than one person at a time?
- How does the *material* of the output (incandescent warmth vs. LED precision) change how the data feels?
