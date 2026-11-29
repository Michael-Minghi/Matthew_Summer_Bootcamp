# Exercise 7: Your canopy in Grasshopper

**Goal:** drive the COMPAS canopy from exercise 6 with Grasshopper sliders and see it in Rhino 8. This completes the pipeline: **your Python module → COMPAS → Grasshopper → Rhino**.
**Time:** 1–2 hours. **Needs:** exercise 6 passing its tests, Rhino 8.

## Steps

1. Make sure `uv run pytest modules/01_Python/exercises/tests/test_ex06_compas_geometry.py` passes.
2. In Grasshopper (Rhino 8): **Maths** → **Script** → **Python 3 Script**.
3. Zoom in and use **⊕** to make inputs `span`, `folds`, `height`, `depth`, `count` and outputs `ribs`, `length`.
4. Paste [`gh_canopy.py`](gh_canopy.py) into the component. Do **TODO 1**: set `EXERCISES_FOLDER` to this folder's path on your computer.
5. The `# r: compas` line installs COMPAS into Rhino's own Python on the first run. Wait for it to finish (it can take a minute).
6. Sliders: span 4–20, folds 1–12 (integer), height 0.2–3, depth 2–15, count 2–20 (integer). Add a **Panel** on `length`.
7. **TODO 2:** read `compas_polyline_to_rhino()` and explain in your logbook why the conversion is needed at all.
8. **TODO 3 (stretch):** loft neighbouring ribs into folded plates (hint in the file). Then bake one version and make a quick render or screenshot.

## Things to notice

- Change `fold_profile()` in VS Code (e.g. make the peaks rounder), save, move a slider: Rhino updates. The logic lives in a tested `.py` file, not inside the canvas.
- `length` is the timber you'd need. Try a few slider settings and note how it changes. That's a design-to-fabrication conversation.

**Done when:** sliders reshape the canopy live, and your logbook has one screenshot plus your answer to TODO 2.

Help: [Grasshopper Script component](https://developer.rhino3d.com/guides/scripting/scripting-component/) · [COMPAS in Rhino 8](https://compas.dev/compas/latest/userguide/cad.rhino8.html)
