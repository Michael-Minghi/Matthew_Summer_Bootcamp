"""Run the auditorium demo: print a report, compare design options, draw the section.

    uv run python modules/01_Python/demo/run_demo.py
    uv run python modules/01_Python/demo/run_demo.py --rows 18 --c-value 0.09

Output goes to modules/01_Python/demo/output/ (ignored by Git): a PNG of the section
and a JSON file you could load into Grasshopper or TouchDesigner.
"""

from __future__ import annotations

import argparse
from dataclasses import replace
from pathlib import Path

from auditorium import SEATED_EYE_HEIGHT, Auditorium, to_compas

OUTPUT = Path(__file__).resolve().parent / "output"


def compare_finishes(base: Auditorium) -> None:
    """Same hall, three ways of finishing it - how does the sound change?"""
    options = {
        "as designed": base.finishes,
        "all hard (concrete)": {key: "concrete" if key != "seating" else "audience" for key in base.finishes},
        "very absorbent": {**base.finishes, "side_walls": "acoustic_panel", "ceiling": "acoustic_panel"},
    }
    print("\nFinish options (same geometry):")
    for label, finishes in options.items():
        hall = replace(base, finishes=dict(finishes))
        uses = ", ".join(hall.suits()) or "-"
        print(f"  {label:<22} RT60 = {hall.reverberation_time():.2f} s   good for: {uses}")


def draw_section(hall: Auditorium, path: Path, show: bool) -> None:
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(11, 5))
    # Stepped seating floor
    ys, zs = zip(*hall.section_profile())
    ax.plot(ys, zs, color="black", linewidth=2, label="seating floor")
    # Stage
    ax.fill([-hall.stage_depth, 0, 0, -hall.stage_depth],
            [0, 0, hall.stage_height, hall.stage_height], color="0.85", label="stage")
    # Sightlines and eyes
    for focus, eye in hall.sightlines():
        ax.plot([focus[1], eye[1]], [focus[2], eye[2]], color="tab:orange", linewidth=0.8)
        ax.plot(eye[1], eye[2], "o", color="tab:blue", markersize=3)
    ax.plot([], [], color="tab:orange", label="sightlines to the stage edge")
    ax.plot([], [], "o", color="tab:blue", label=f"eyes ({SEATED_EYE_HEIGHT:.2f} m above floor)")
    ax.set_aspect("equal")
    ax.set_xlabel("distance from the stage edge (m)")
    ax.set_ylabel("height (m)")
    ax.set_title(f"{hall.rows} rows, C = {hall.c_value * 1000:.0f} mm, "
                 f"RT60 = {hall.reverberation_time():.2f} s")
    ax.legend(loc="upper left", fontsize=8)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    print(f"\nSaved the section drawing to {path}")
    if show:
        plt.show()
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--rows", type=int, default=12)
    parser.add_argument("--c-value", type=float, default=0.12, help="sightline clearance in metres")
    parser.add_argument("--no-show", action="store_true", help="save the drawing without opening a window")
    args = parser.parse_args()

    hall = Auditorium(rows=args.rows, c_value=args.c_value)
    print(hall.report())
    compare_finishes(hall)

    try:
        geometry = to_compas(hall)
        edge_length = sum(outline.length for outline in geometry["rows"])
        print(f"\nCOMPAS: {len(geometry['rows'])} row outlines, {len(geometry['sightlines'])} sightlines. "
              f"Total length of row edges (e.g. for a timber nosing): {edge_length:.1f} m")
    except ImportError:
        print("\n(COMPAS isn't installed - run `uv sync` to add it.)")

    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "auditorium.json").write_text(hall.to_json(), encoding="utf-8")
    draw_section(hall, OUTPUT / "auditorium_section.png", show=not args.no_show)


if __name__ == "__main__":
    main()
