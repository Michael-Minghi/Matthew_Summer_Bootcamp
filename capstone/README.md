# 07 · Capstone: one responsive space, end to end

> Weeks 9 and 10: one responsive prototype (sense → decide → respond), documented like a real project

**Why this matters for your thesis.** Everything so far was a part. The capstone is the whole: a small responsive space that senses people, decides something, and responds with light, motion, sound or projection. It's a dress rehearsal for your thesis, technically (can you make the full chain work reliably?) and as process (can you plan, test, document and present it?). If it goes well, it can become the first experiment in your thesis.

## The brief

> Design and build a **responsive prototype**, at 1:1 or as a model, in which a person's **presence or action** changes a **spatial quality**: light, enclosure, motion or sound. It must work for a visitor who has never been told how to use it.

**It must use:**

- at least one **input**: the camera (module 03) and/or a sensor (05);
- **TouchDesigner as the brain** (04), with at least two states or cues;
- at least one **physical output** through the Arduino (05), and optionally projection or sound;
- one design decision informed by **computation** in Python, COMPAS or Grasshopper (01): a layout, a pattern, sizing, a power budget.

**Deliverables (end of week 10):**

1. **The working prototype**, demonstrated live to Michael (a video call is fine).
2. **A 60–90 second video**: what it is, someone using it, how it works.
3. **`capstone/project/README.md`**, from the [template](template/CAPSTONE_README_TEMPLATE.md): concept, diagram, how to run it, what you learned.
4. **Logbook entries** for weeks 9 and 10.
5. **A five-minute crit**: three slides or just the prototype. Expect questions.

## Three flavours (pick one, or propose your own)

| | A. Threshold | B. Stage | C. Listening room |
|---|---|---|---|
| **Idea** | a doorway or corridor that notices you: light gathers around you, a screen of louvres opens as you approach | a small stage where a performer's hands play the space: projection follows the gestures, cues change the scene | a room that shows its own sound: voices and claps become light and motion, revealing how the space reverberates |
| **Input** | presence (camera background subtraction) + distance sensor | hand tracking (MediaPipe) + keyboard cues | microphone (TouchDesigner audio analysis) |
| **Output** | servo louvres + LED strip | projection (mapped onto a model) + light | LED strip as a level meter + projected spectrum |
| **Computation** | louvre spacing and opening angles in Python/COMPAS | stage geometry and sightlines (the auditorium demo) | RT60 of the space vs. what you measure (01 ex03 + 04 ex02) |
| **Builds on** | 03 demo, 04 ex04, 05 ex04–07 | 03 ex05, 04 ex05–06 | 04 ex02, 05 ex07 |

Your thesis interests (HCI, stage, acoustics, performance) are all in there. Pick the one you'd most like to show a jury.

## Plan for the two weeks

| When | Do | Check |
|---|---|---|
| week 9, sessions 1–2 (X1) | **Proposal:** fill in the top half of the project README: concept, sketch, system diagram, parts list. Run `/plan` with Claude, then **agree it with Michael** in a pull request. | proposal merged |
| week 9, sessions 3–5 (X2) | **The ugliest version that works, end to end:** input → TouchDesigner → output, using fake data where something isn't ready (`tools/osc_test_sender.py`). | the full chain runs once |
| week 10, sessions 1–2 (X3) | **Make it good:** the mapping, the timing, the materials. Test with two people who haven't seen it. Note what confused them. | it works for a stranger |
| week 10, sessions 3–5 (X4, X5) | **Document and rehearse:** video, README, logbook. Rehearse the crit. Run `/crit` if you made it ([02_Claude ex05](../modules/02_Claude/exercises/ex05_write_your_own_skill.md)). | crit with Michael |

Rules of thumb: **freeze features at the end of week 10's second session**. **Commit at every working state.** Have a **backup plan** for each part (fake data for the input, a pre-recorded video for the output).

## How it will be judged (use this yourself)

| | 1: not yet | 2: working | 3: impressive |
|---|---|---|---|
| **Experience** | you have to explain it before people can use it | people understand it after trying | people *want* to keep playing |
| **Chain** | works only sometimes | works reliably for 10 minutes | robust, with sensible behaviour when no one is there |
| **Design** | a technical demo | a spatial idea is clear | the mapping and materials make the idea land |
| **Process** | few commits, no logbook | regular commits, logbook, README | a reader can rebuild it from the repo |
| **Reflection** | describes what was done | explains why | connects to precedents and to the thesis |

## In this folder

| Folder | What's inside |
|---|---|
| [`template/`](template/) | [`CAPSTONE_README_TEMPLATE.md`](template/CAPSTONE_README_TEMPLATE.md): copy it to `capstone/project/README.md` to start |
| `project/` | *(you make this in week 9)* your capstone: code, `.toe`, sketches, README |
