"""Template: describing a building element with classes.

A class is a blueprint; an object is one built thing made from it.
Like a Grasshopper cluster or a Rhino block definition: define it once,
place as many instances as you like, each with its own values.

Copy this file and rename the classes for your own element.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass
class Panel:
    """A simple data class: Python writes __init__ and __repr__ for you."""

    name: str
    width: float   # m
    height: float  # m
    material: str = "timber"

    @property
    def area(self) -> float:
        """A property: computed from other values, read like an attribute (panel.area)."""
        return self.width * self.height

    def scaled(self, factor: float) -> "Panel":
        """A method that returns a NEW panel instead of changing this one."""
        return Panel(self.name, self.width * factor, self.height * factor, self.material)


@dataclass
class Wall:
    """A class that contains other objects ("composition": a wall HAS panels)."""

    name: str
    panels: List[Panel] = field(default_factory=list)  # each wall gets its own new list

    def add(self, panel: Panel) -> None:
        self.panels.append(panel)

    def total_area(self) -> float:
        return sum(p.area for p in self.panels)


class AcousticPanel(Panel):
    """Inheritance: an AcousticPanel IS a Panel, with one extra idea."""

    def __init__(self, name: str, width: float, height: float, absorption: float) -> None:
        super().__init__(name, width, height, material="acoustic felt")
        self.absorption = absorption

    def absorption_area(self) -> float:
        return self.area * self.absorption


if __name__ == "__main__":
    wall = Wall("north wall")
    wall.add(Panel("P1", 1.2, 2.4))
    wall.add(AcousticPanel("A1", 1.2, 2.4, absorption=0.8))
    print(wall)
    print(f"Total area: {wall.total_area():.2f} m2")
