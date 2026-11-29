# Exercise 1: Fundamentals and a "breathing" room

**Goal:** get comfortable with the interface and the two families you'll use most: TOPs (images) and CHOPs (numbers).
**Time:** the official course at your own pace (weeks 3 and 4, tasks T2 and T3), then 2 hours for the sketch (week 5, task T4).

## Part A: the official course

Work through the start of the official **[100 Series: TouchDesigner Fundamentals](https://learn.derivative.ca/courses/100-fundamentals/)**: the interface, then TOPs, then CHOPs. Follow along in TouchDesigner. Don't just watch. Note in your logbook three things that surprised you.

## Part B: build a breathing room

Save a new project as `modules/04_Interaction_TouchDesigner/exercises/ex01_fundamentals.toe`, then build:

1. **LFO CHOP** `lfo1`: **Frequency** `0.25` (one breath every 4 seconds). A sine wave goes from −1 to 1.
2. **Math CHOP** `math_breath`: **From Range** `-1` `1` → **To Range** `0.2` `1`.
3. **Null CHOP** `null_breath`.
4. **Noise TOP** `noise1` at 1280 × 720, for a soft, cloudy texture (play with its parameters).
5. **Level TOP** `level1` after it. Give its **Opacity** the expression `op('null_breath')['chan1']`. Hover over the channel in the CHOP's viewer if your channel has another name.
6. **Null TOP** `out_visual`.
7. Make the clouds drift: give one of the Noise TOP's **Translate** values the expression `absTime.seconds * 0.1`.

**Make it yours (pick two):**

- a second, faster LFO that adds a flicker;
- a Circle TOP "sun" that rises and sets with the breath (`Over TOP`);
- colour that changes over time (Constant TOP + an expression on its Color);
- a **Feedback TOP** loop for trails. Look it up in the docs or the course.

## Reflect (logbook)

In three sentences, in your own words: what's the difference between a TOP and a CHOP? What does a Null do, and why put one at the end of every chain? What's an expression?

**Done when:** the `.toe` is committed, a screenshot or GIF is in your logbook, and your three sentences are written.
