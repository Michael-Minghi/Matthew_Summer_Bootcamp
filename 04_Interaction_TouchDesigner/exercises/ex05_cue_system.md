# Exercise 5: A cue system, running a show

**Goal:** think like a stage designer. Build a show made of **scenes**, moved through with **cues**, like a lighting desk. Along the way, use your object-oriented Python inside TouchDesigner.
**Time:** 3–4 hours.

Theatres and concerts are run from a **cue list**: "cue 12: house lights to 20 %, projection fades to scene B over 3 seconds". The operator presses GO. Your installation can work the same way, with GO pressed by a key, a sensor or a timer.

## Build it

1. **Three scenes.** Reuse what you've made: the breathing room (ex01), the hand circle (demo), the audio-reactive piece (ex02). Each ends in a Null TOP (`out_scene0`, `out_scene1`, `out_scene2`). Copy the networks into one project, `exercises/ex05_cue_system.toe`.
2. **A Base COMP** `show`. Inside it:
   - three **Select TOPs** (`scene0`, `scene1`, `scene2`) whose **TOP** parameter points at your scenes (`/project1/out_scene0` …);
   - a **Switch TOP** `scene_switch` with all three wired in, and **Blend between Inputs** On;
   - an **Out TOP** after it, so the scene leaves the component.
3. **The cue list, as a class.** Copy [`../template/scripts/extension_template.py`](../template/scripts/extension_template.py) to `exercises/scripts/show_ext.py`. Inside `show`, add a Text DAT `show_ext` and sync it to that file (File page). Then, on `show`'s **Extensions** page:
   - **Extension Object 1**: `op('./show_ext').module.ShowExt(me)`
   - **Promote Extension 1**: On
   - press **Re-Init Extensions**.
4. **GO buttons.** Add a **Keyboard In CHOP** watching the keys `n` (next) and `r` (reset). Look at its viewer for the channel names (with naming *by Key Name* they look like `kn` and `kr`). Copy [`../template/scripts/chopexec_template.py`](../template/scripts/chopexec_template.py) to `exercises/scripts/show_keys.py`, link it to a CHOP Execute DAT watching the keyboard CHOP (**Off to On** On), and fill in `onOffToOn`:

   ```python
   def onOffToOn(channel, sampleIndex, val, prev):
       if channel.name == "kn":
           op("show").Next()
       elif channel.name == "kr":
           op("show").Reset()
       return
   ```

5. **Check:** press `n` (click the network first so TouchDesigner has the keyboard). The scene changes, and the Textport (*Dialogs → Textport*, or `Alt+Shift+T`) prints `cue 1 -> scene 1`.

## Make it a show

- **Fades, not cuts.** Right now the index jumps. Make `GoTo()` set a Constant CHOP `cue_target` instead, smooth it with a Lag CHOP (about 2 seconds), and give the Switch TOP's **Index** the lagged value as an expression. Now cues cross-fade.
- **Cue names.** Change `self.cues` into a list of dictionaries: `{"scene": 1, "name": "Arrival", "fade": 3.0}`, and print the name.
- **Automatic GO.** Advance from a sensor: someone arrives (`presence_found` goes 0 → 1) → `Next()`. Add a minimum time between cues so it can't flicker.

**Reflect (logbook):** write your show's cue list as a table (cue, scene, fade, trigger). That's exactly how a stage manager would read it.

**Done when:** `n` and `r` work, cues fade, and a screen recording of a three-cue "show" is in your logbook.

Further looking: [Es Devlin](https://esdevlin.com) and [Stufish](https://stufish.com) (see [06_References](../../06_References/README.md)).
