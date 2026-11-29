"""auditorium.py - a small parametric auditorium, written with classes.

This is the 01_Python demo. Read it top to bottom: it is meant to be read.

It answers two questions every theatre designer asks:
  1. SIGHTLINES - how steep must the seating be so every row sees the stage
     over the heads in front?  (the "C-value" method)
  2. ACOUSTICS  - how long does sound ring in the room?  (Sabine's formula)

The same file runs in three places:
  * in VS Code:        uv run python modules/01_Python/demo/run_demo.py
  * in the tests:      uv run pytest tests/test_auditorium.py
  * inside Grasshopper (Rhino 8), through gh_auditorium.py
Rhino 8 uses Python 3.9, so this file sticks to Python 3.9 features.

Units: metres and seconds. The y axis points from the stage into the seating,
z points up. The point of focus (what everyone must see) is the front edge of
the stage, at y = 0 and z = stage_height.
"""

from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional, Tuple

Point3 = Tuple[float, float, float]

# Typical seated eye height above the floor the seat stands on.
SEATED_EYE_HEIGHT = 1.10


# ---------------------------------------------------------------------------
# 1. Materials and surfaces (for acoustics)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Material:
    """A finish, described by how much sound it soaks up.

    `absorption` is the Sabine absorption coefficient (alpha) at 500 Hz:
    0.0 reflects all sound (hard), 1.0 absorbs all of it (like an open window).
    """

    name: str
    absorption: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.absorption <= 1.0:
            raise ValueError(f"absorption of {self.name} must be between 0 and 1")


# Rough textbook values at 500 Hz. Good enough to compare design options;
# use a proper data sheet for a real building.
MATERIALS: Dict[str, Material] = {
    "concrete": Material("painted concrete", 0.02),
    "plasterboard": Material("plasterboard on studs", 0.05),
    "timber": Material("timber panelling", 0.10),
    "glass": Material("glazing", 0.04),
    "carpet": Material("carpet on concrete", 0.25),
    "curtain": Material("heavy curtain", 0.55),
    "acoustic_panel": Material("acoustic absorber panel", 0.85),
    "audience": Material("audience in upholstered seats", 0.85),
}


@dataclass
class Surface:
    """A named area of the room with one material."""

    name: str
    area: float  # m2
    material: Material

    @property
    def absorption_area(self) -> float:
        """Area x absorption coefficient, in m2 'sabins'."""
        return self.area * self.material.absorption


def sabine_rt60(volume: float, surfaces: List[Surface]) -> float:
    """Reverberation time in seconds: RT60 = 0.161 * V / A (Sabine, metric units)."""
    total_absorption = sum(s.absorption_area for s in surfaces)
    if total_absorption <= 0:
        raise ValueError("the room needs at least some absorption")
    return 0.161 * volume / total_absorption


# Rough "good" reverberation times for different uses (seconds, mid frequencies).
RT60_TARGETS: Dict[str, Tuple[float, float]] = {
    "speech / lecture": (0.6, 1.0),
    "drama theatre": (0.9, 1.3),
    "chamber music": (1.3, 1.7),
    "orchestra": (1.8, 2.2),
}


# ---------------------------------------------------------------------------
# 2. Seating rows (for sightlines)
# ---------------------------------------------------------------------------

@dataclass
class SeatingRow:
    """One row of seats, as calculated by Auditorium.seating_rows()."""

    number: int          # 1 = front row
    distance: float      # D: horizontal distance from the eye to the point of focus (m)
    floor_level: float   # height of this row's floor above the front row's floor (m)
    eye_height: float    # R: height of the eye above the point of focus (m)
    riser: float         # N: step up to the next row (m); 0 for the last row
    clearance: Optional[float]  # C actually achieved over the row in front (m); None for row 1


@dataclass
class Auditorium:
    """A rectangular hall: a stage at one end, stepped seating rising away from it.

    Change any number and every derived value (rows, volume, RT60...) follows.
    """

    rows: int = 12
    row_depth: float = 0.90          # T: front-to-back depth of one row (m)
    first_row_distance: float = 4.0  # D of the front row (m)
    stage_height: float = 0.90       # stage floor above the front row floor (m)
    stage_depth: float = 6.0         # m
    width: float = 14.0              # m
    room_height: float = 9.0         # floor of the front row to the ceiling (m)
    c_value: float = 0.12            # target clearance over the eyes in front (m): 0.06 ok, 0.09 good, 0.12 excellent
    riser_step: float = 0.01         # round risers UP to this construction increment (m)
    finishes: Dict[str, str] = field(default_factory=lambda: {
        "ceiling": "plasterboard",
        "side_walls": "timber",
        "back_wall": "acoustic_panel",
        "stage_wall": "curtain",
        "stage_floor": "timber",
        "seating": "audience",
    })

    # -- sightlines ---------------------------------------------------------

    def _round_up(self, value: float) -> float:
        if self.riser_step <= 0:
            return value
        steps = math.ceil(round(value / self.riser_step, 9))
        return steps * self.riser_step

    def seating_rows(self) -> List[SeatingRow]:
        """Work out the riser for every row so each one sees over the row in front.

        For a row with eye distance D and eye height R (above the focus), the next
        row sits T further back. Its sightline must pass C above this row's eye,
        which by similar triangles gives the riser:

            N = (R + C) * (D + T) / D - R
        """
        if self.rows < 1:
            raise ValueError("an auditorium needs at least one row")
        t = self.row_depth
        distance = self.first_row_distance
        floor = 0.0
        eye = SEATED_EYE_HEIGHT - self.stage_height
        result: List[SeatingRow] = []
        for number in range(1, self.rows + 1):
            if number < self.rows:
                riser = (eye + self.c_value) * (distance + t) / distance - eye
                riser = max(0.0, self._round_up(riser))
            else:
                riser = 0.0
            clearance = None
            if result:
                previous = result[-1]
                # Height of this row's sightline where it passes the previous row's eye:
                clearance = eye * previous.distance / distance - previous.eye_height
            result.append(SeatingRow(number, distance, floor, eye, riser, clearance))
            floor += riser
            eye += riser
            distance += t
        return result

    # -- geometry -----------------------------------------------------------

    def section_profile(self) -> List[Tuple[float, float]]:
        """The stepped floor as (y, z) points, from the front of row 1 to the back wall."""
        half = self.row_depth / 2
        points: List[Tuple[float, float]] = []
        for row in self.seating_rows():
            front, back = row.distance - half, row.distance + half
            points.append((front, row.floor_level))
            points.append((back, row.floor_level))
        return points

    @property
    def length(self) -> float:
        """Back of the stage to the back of the last row (m)."""
        last = self.seating_rows()[-1]
        return self.stage_depth + last.distance + self.row_depth / 2

    def row_outlines(self) -> List[List[Point3]]:
        """One closed rectangle per row, at floor level, for drawing in 3D."""
        half_t, half_w = self.row_depth / 2, self.width / 2
        outlines = []
        for row in self.seating_rows():
            y0, y1, z = row.distance - half_t, row.distance + half_t, row.floor_level
            outlines.append([(-half_w, y0, z), (half_w, y0, z), (half_w, y1, z),
                             (-half_w, y1, z), (-half_w, y0, z)])
        return outlines

    def stage_outline(self) -> List[Point3]:
        half_w, z = self.width / 2, self.stage_height
        return [(-half_w, 0.0, z), (half_w, 0.0, z), (half_w, -self.stage_depth, z),
                (-half_w, -self.stage_depth, z), (-half_w, 0.0, z)]

    def focus_point(self) -> Point3:
        return (0.0, 0.0, self.stage_height)

    def sightlines(self) -> List[Tuple[Point3, Point3]]:
        """Lines from the focus point to the eye of a seat in the middle of each row."""
        focus = self.focus_point()
        return [(focus, (0.0, row.distance, row.floor_level + SEATED_EYE_HEIGHT))
                for row in self.seating_rows()]

    # -- acoustics ----------------------------------------------------------

    def volume(self) -> float:
        """Air volume (m3): the box, minus the solid stage and the solid stepped seating."""
        box = self.width * self.length * self.room_height
        stage = self.width * self.stage_depth * self.stage_height
        seating = self.width * sum(self.row_depth * r.floor_level for r in self.seating_rows())
        return box - stage - seating

    def surfaces(self) -> List[Surface]:
        """The room's surfaces, simplified to flat rectangles."""
        m = {key: MATERIALS[name] for key, name in self.finishes.items()}
        seating_depth = self.rows * self.row_depth
        return [
            Surface("ceiling", self.width * self.length, m["ceiling"]),
            Surface("side walls", 2 * self.length * self.room_height, m["side_walls"]),
            Surface("back wall", self.width * self.room_height, m["back_wall"]),
            Surface("stage wall", self.width * self.room_height, m["stage_wall"]),
            Surface("stage floor", self.width * self.stage_depth, m["stage_floor"]),
            Surface("seating", self.width * seating_depth, m["seating"]),
        ]

    def reverberation_time(self) -> float:
        return sabine_rt60(self.volume(), self.surfaces())

    def suits(self) -> List[str]:
        """Which uses this reverberation time is roughly right for."""
        rt = self.reverberation_time()
        return [use for use, (low, high) in RT60_TARGETS.items() if low <= rt <= high]

    # -- output -------------------------------------------------------------

    def report(self) -> str:
        rows = self.seating_rows()
        lines = [f"Auditorium: {self.rows} rows, {self.width:.1f} m wide, C-value target {self.c_value * 1000:.0f} mm",
                 "row   D (m)  floor (m)  riser (mm)  C achieved (mm)"]
        for r in rows:
            achieved = "  -" if r.clearance is None else f"{r.clearance * 1000:5.0f}"
            lines.append(f"{r.number:>3}  {r.distance:6.2f}  {r.floor_level:9.2f}  {r.riser * 1000:10.0f}  {achieved:>15}")
        rt = self.reverberation_time()
        lines += [f"Total rise of the seating: {rows[-1].floor_level:.2f} m",
                  f"Air volume: {self.volume():.0f} m3",
                  f"Reverberation time (Sabine): {rt:.2f} s",
                  "Good for: " + (", ".join(self.suits()) or "none of our targets - try other finishes")]
        return "\n".join(lines)

    def to_dict(self) -> dict:
        return {
            "inputs": {"rows": self.rows, "row_depth": self.row_depth,
                       "first_row_distance": self.first_row_distance, "stage_height": self.stage_height,
                       "stage_depth": self.stage_depth, "width": self.width,
                       "room_height": self.room_height, "c_value": self.c_value,
                       "finishes": dict(self.finishes)},
            "rows": [asdict(r) for r in self.seating_rows()],
            "volume_m3": round(self.volume(), 2),
            "rt60_s": round(self.reverberation_time(), 3),
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2)


# ---------------------------------------------------------------------------
# 3. COMPAS: the same geometry as real geometry objects
# ---------------------------------------------------------------------------

def to_compas(hall: Auditorium) -> Dict[str, list]:
    """Convert the plain (x, y, z) tuples into COMPAS geometry.

    COMPAS objects know things about themselves (length, transformations...)
    and COMPAS can draw them in Rhino, Grasshopper, Blender or its own viewer.
    COMPAS is imported here, inside the function, so the rest of this file
    still works where COMPAS isn't installed.
    """
    from compas.geometry import Line, Point, Polyline

    return {
        "rows": [Polyline([Point(*p) for p in outline]) for outline in hall.row_outlines()],
        "stage": [Polyline([Point(*p) for p in hall.stage_outline()])],
        "sightlines": [Line(Point(*a), Point(*b)) for a, b in hall.sightlines()],
    }


if __name__ == "__main__":
    print(Auditorium().report())
