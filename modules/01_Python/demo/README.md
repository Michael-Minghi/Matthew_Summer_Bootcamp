# Demo: a parametric auditorium

`auditorium.py` models a small hall with a stage and stepped seating. Change a number (rows, row depth, the C-value) and everything else follows: the risers, the floor levels, the room volume, and how long sound rings in the room.

It's written to be **read**. Open it next to this page.

## Run it

```powershell
uv run python modules/01_Python/demo/run_demo.py
uv run python modules/01_Python/demo/run_demo.py --rows 18 --c-value 0.09
```

You get a table of rows and risers, a comparison of three finish options, a COMPAS summary, and a drawing of the section saved to `modules/01_Python/demo/output/auditorium_section.png` (the `output/` folder is ignored by Git; rerun the script to rebuild it).

## What's inside, and why it's built this way

| Part | What it shows you |
|---|---|
| `Material`, `Surface` (dataclasses) | small classes that just hold data, and a property (`absorption_area`) calculated from it |
| `sabine_rt60()` | a plain function: data in, number out. Easy to test. |
| `SeatingRow` | the result of a calculation, as an object with named fields instead of a mystery tuple |
| `Auditorium` | the main class: inputs as fields, everything else as methods that calculate from them. No stored results that could go stale. |
| `to_compas()` | the same geometry as COMPAS objects that can measure and transform themselves, and that COMPAS can draw in Rhino or Blender |
| `tests/test_auditorium.py` (repo root) | how we know the maths is right: e.g. "every row sees over the row in front" |

**The sightline rule (C-value).** A seated spectator must see the front edge of the stage over the eyes of the person in front, with a margin *C* (60 mm acceptable with staggered seats, 90 mm good, 120 mm excellent). By similar triangles, the riser to the next row is `N = (R + C)(D + T) / D − R`, where *D* is the horizontal distance from the eye to the stage edge, *R* the eye's height above it, and *T* the row depth.

**Sabine's formula.** `RT60 = 0.161 · V / A`: the time for sound to fade by 60 dB grows with room volume *V* and shrinks with total absorption *A* (area × absorption coefficient, summed over every surface). A drama theatre wants roughly 0.9–1.3 s, an orchestra hall 1.8–2.2 s.

## In Grasshopper (Rhino 8)

1. Open Rhino 8, type `Grasshopper`, press Enter.
2. **Maths** tab → **Script** group → drag a **Python 3 Script** component onto the canvas.
3. Zoom in on the component until small **⊕ / ⊖** buttons appear. Make **inputs** `rows`, `row_depth`, `c_value`, `stage_height`, `width` and **outputs** `rows_out`, `stage`, `sightlines`, `report` (right-click a name to rename it).
4. Double-click the component, delete the example code, and paste in all of [`gh_auditorium.py`](gh_auditorium.py).
5. In the pasted code, change `REPO_DEMO_FOLDER` to where `modules/01_Python/demo` is on your computer. (In VS Code: right-click the `demo` folder → **Copy Path**.)
6. Add **Number Slider**s (Params tab): rows 5–30 (integers), row_depth 0.8–1.2, c_value 0.06–0.15, stage_height 0.3–1.2, width 8–25. Connect them. Connect a **Panel** to `report`.
7. Move the sliders. The seating, stage and sightlines update in Rhino.

**The best part:** edit `auditorium.py` in VS Code (say, change `SEATED_EYE_HEIGHT`), save, and nudge a slider. Grasshopper reloads the file, so your change shows up in Rhino. The logic lives in one place and is tested.

> [!TIP]
> If the component turns red, hover over it or open it to read the error. The most common one is `No module named 'auditorium'`: check the folder path in step 5.
