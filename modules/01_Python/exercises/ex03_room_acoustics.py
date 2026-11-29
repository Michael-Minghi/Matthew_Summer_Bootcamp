"""Exercise 3 - Room acoustics (classes: objects that hold other objects)

Goal: model a room as objects and predict how long sound rings in it.
You'll practise: writing classes, __init__, methods, lists of objects, raising errors.

Background - Sabine's formula (1898), the first maths of room acoustics:
    RT60 = 0.161 x V / A
    RT60  reverberation time: seconds for a sound to fade by 60 dB
    V     room volume in m3
    A     total absorption = sum of (area x absorption coefficient) over all surfaces
A lecture room wants about 0.6-1.0 s, a concert hall about 1.8-2.2 s.

Check:  uv run pytest modules/01_Python/exercises/tests/test_ex03_room_acoustics.py
Run:    uv run python modules/01_Python/exercises/ex03_room_acoustics.py
Stuck?  /hint ex03_room_acoustics
"""

from __future__ import annotations

from typing import List


class Material:
    """A finish and its absorption coefficient at 500 Hz (0 = hard, 1 = soaks up everything).

    This class is finished - use it as an example for the others.
    """

    def __init__(self, name: str, absorption: float) -> None:
        if not 0.0 <= absorption <= 1.0:
            raise ValueError("absorption must be between 0 and 1")
        self.name = name
        self.absorption = absorption

    def __repr__(self) -> str:
        return f"Material({self.name!r}, {self.absorption})"


CONCRETE = Material("concrete", 0.02)
TIMBER = Material("timber panelling", 0.10)
CARPET = Material("carpet", 0.25)
ACOUSTIC_PANEL = Material("acoustic panel", 0.85)


class Surface:
    """A named area with one material."""

    def __init__(self, name: str, area: float, material: Material) -> None:
        raise NotImplementedError("TODO 1: store name, area and material on self")

    def absorption_area(self) -> float:
        """area x the material's absorption coefficient (m2 'sabins')."""
        raise NotImplementedError("TODO 2")

    def __repr__(self) -> str:
        return f"Surface({self.name!r}, {self.area} m2, {self.material.name})"


class Room:
    """A box-shaped room with a list of surfaces."""

    def __init__(self, name: str, width: float, length: float, height: float) -> None:
        raise NotImplementedError("TODO 3: store the four values, and start an EMPTY list self.surfaces")

    def volume(self) -> float:
        raise NotImplementedError("TODO 4")

    def add_surface(self, surface: Surface) -> None:
        raise NotImplementedError("TODO 5")

    def add_box_finishes(self, floor: Material, ceiling: Material, walls: Material) -> None:
        """Add three surfaces covering the whole box: "floor", "ceiling" and "walls".

        The floor and ceiling are width x length each; the four walls together are
        2 x (width + length) x height. Use add_surface() for each.
        """
        raise NotImplementedError("TODO 6")

    def total_absorption(self) -> float:
        """Sum of absorption_area() over all surfaces."""
        raise NotImplementedError("TODO 7")

    def reverberation_time(self) -> float:
        """Sabine's RT60 in seconds. Raise ValueError if there is no absorption at all."""
        raise NotImplementedError("TODO 8")


if __name__ == "__main__":
    hall = Room("rehearsal room", width=10, length=15, height=6)
    hall.add_box_finishes(floor=TIMBER, ceiling=CONCRETE, walls=CONCRETE)
    print(f"{hall.name}: {hall.volume():.0f} m3, RT60 = {hall.reverberation_time():.2f} s (very echoey)")
    hall.add_surface(Surface("absorbers on the back wall", 40, ACOUSTIC_PANEL))
    print(f"With 40 m2 of acoustic panels: RT60 = {hall.reverberation_time():.2f} s")
