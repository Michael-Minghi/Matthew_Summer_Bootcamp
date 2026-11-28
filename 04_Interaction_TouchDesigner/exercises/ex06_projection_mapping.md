# Exercise 6 (stretch): Projection mapping onto a model

**Goal:** put light *onto* architecture: map content precisely onto the faces of a physical model, and make it react.
**Time:** 3–5 hours. **Needs:** a projector, or a second monitor to rehearse on, and a model.

1. **Make a model.** Three or four white boxes of different sizes (card, foam board or offcuts) on a table, against a wall. Matte white works best. Fix everything down with tape: if anything moves, the mapping breaks.
2. **Kantan Mapper.** Open the Palette (left side of the window) → **Mapping** → drag **kantanMapper** into your network. It lets you draw a shape over each face of your model and give it its own content. Read [the Kantan Mapper docs](https://docs.derivative.ca/Palette:kantanMapper) for its window and tools.
3. **Content per face:** a scene from [exercise 5](ex05_cue_system.md), the hand circle, a Noise TOP, plain colour. Keep it simple at first, for example solid colours per face, to check the edges.
4. **Output to the projector** with a **Window COMP**:
   - **Window Operator**: the mapper's output (put a Null TOP `out_projector` after it);
   - **Borders**: Off; **Opening Size**: *Fill Location*; pick the projector as the display;
   - press **Open as Separate Window**. For the final show, Derivative recommends **Open as Perform Window**.
   Docs: [Window COMP](https://docs.derivative.ca/Window_COMP).
5. **Make it respond.** At least one face reacts to presence or the hand (OSC from module 03), and one to sound or the distance sensor.
6. **Document it.** Photograph and film it in the dark, from where a visitor would stand. Don't film people without their consent.

> [!NOTE]
> The Non-Commercial licence caps output at 1280 × 1280, so on a 1920 × 1080 projector your picture is a little soft. That's fine for model-scale tests. Think about an Educational licence before the thesis show (see the [module README](../README.md)).

**Reflect (logbook):** what changed in how you read the model when light moved across it? One idea from this that could go into your thesis.

**Done when:** at least three faces are mapped cleanly, one reacts to a person, and photos and a video are in your logbook.
