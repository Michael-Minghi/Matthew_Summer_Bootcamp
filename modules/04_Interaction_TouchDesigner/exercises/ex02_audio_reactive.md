# Exercise 2: Audio-reactive, and listening to a room

**Goal:** treat sound as data. Make visuals respond to loudness and pitch, and use it to *see* how a room sounds.
**Time:** 3–4 hours.

## Part A: loudness → visuals

1. Sound in, one of:
   - **Audio Device In CHOP**: your laptop's microphone. Windows may ask for microphone permission (*Settings → Privacy & security → Microphone*).
   - **Audio File In CHOP**: a music file. Keep audio files *outside* the repo, or in an ignored folder: they're big and usually copyrighted.
2. **Analyze CHOP** `analyze_level`: **Function** *RMS Power*. That's the loudness, one number.
3. **Math CHOP**: scale it to roughly 0..1. Watch the values while you talk, clap or play music, and pick the **From Range** that fits. Then add a **Limit CHOP** (*Clamp*, 0..1).
4. **Lag CHOP** (try `0` and `0.3`: jump up immediately, fall back slowly, like a VU meter) → **Null CHOP** `null_level`.
5. Drive something with `op('null_level')['chan1']` (check your channel's name): the circle's radius from the demo, the Level TOP opacity from exercise 1, or both.

## Part B: pitch → visuals (frequency bands)

1. **Audio Spectrum CHOP** after your sound source. It shows the energy at every frequency (its viewer looks like a mountain range).
2. Turn it into an image: **CHOP to TOP**, then stretch and colour it. You now have a spectrum visualiser.
3. Easier, and very useful: the Palette's **audioAnalysis** component (type its name into the Palette's search box). It gives ready-made `low`, `mid` and `high` levels plus kick and snare detection. ([docs](https://docs.derivative.ca/Palette:audioAnalysis)) Map `low` to size and `high` to brightness.

## Part C: architecture tie-in, hearing reverberation

In [01_Python exercise 3](../../01_Python/exercises/ex03_room_acoustics.py) you *calculated* reverberation time (RT60) with Sabine's formula. Now *observe* it.

1. Add a **Trail CHOP** after `analyze_level`. It draws the last few seconds as a graph.
2. Clap once, sharply, in three spaces: a bathroom or stairwell (hard surfaces), your bedroom (soft furnishings), and outdoors. Screenshot the Trail CHOP each time.
3. Compare the decays. Which room "rings" longest? Does that match what Sabine's formula predicts from the room's materials?

This is only qualitative (a laptop microphone isn't a measurement microphone), but it connects the numbers to what you hear.

**Done when:** loudness and at least one frequency band drive your visuals, and your logbook has the three clap screenshots with two sentences comparing them.
