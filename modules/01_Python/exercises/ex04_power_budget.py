"""Exercise 4 - Power budget for an installation (inheritance)

Goal: before you buy a power supply for LEDs and motors, add up what they draw.
Getting this wrong is the most common way installations flicker, reset or melt cables.
You'll practise: inheritance (a subclass IS a kind of its parent class), super(),
overriding a method, and treating different objects the same way ("polymorphism").

Rules of thumb used here (always check your parts' data sheets):
  * one addressable LED (NeoPixel / WS2812) at full white draws about 0.060 A at 5 V
  * a small hobby servo (SG90) can draw about 0.7 A when it pushes hard ("stall")
  * an Arduino Uno itself draws about 0.05 A

Check:  uv run pytest modules/01_Python/exercises/tests/test_ex04_power_budget.py
Run:    uv run python modules/01_Python/exercises/ex04_power_budget.py
Stuck?  /hint ex04_power_budget
"""

from __future__ import annotations

import math
from typing import List, Optional

AMPS_PER_PIXEL = 0.060


class Device:
    """Anything that needs power. Finished - but `current()` must be provided by each subclass."""

    def __init__(self, name: str, voltage: float = 5.0) -> None:
        self.name = name
        self.voltage = voltage

    def current(self) -> float:
        """Amps this device draws in the worst case."""
        raise NotImplementedError(f"{type(self).__name__} must define current()")

    def power(self) -> float:
        """Watts = volts x amps."""
        return self.voltage * self.current()

    def describe(self) -> str:
        return f"{self.name}: {self.current():.2f} A at {self.voltage:g} V = {self.power():.1f} W"


class Microcontroller(Device):
    """A finished example of a subclass. Read it, then write the two below the same way."""

    def __init__(self, name: str = "Arduino Uno") -> None:
        super().__init__(name, voltage=5.0)   # run the parent's __init__ first

    def current(self) -> float:               # replace ("override") the parent's method
        return 0.05


class LedStrip(Device):
    """A strip of addressable LEDs. brightness: 0.0 (off) to 1.0 (full white)."""

    def __init__(self, name: str, pixels: int, brightness: float = 1.0) -> None:
        raise NotImplementedError("TODO 1: call super().__init__ (5 V), then store pixels and brightness")

    def current(self) -> float:
        raise NotImplementedError("TODO 2: pixels x AMPS_PER_PIXEL x brightness")


class Servo(Device):
    """A hobby servo motor."""

    def __init__(self, name: str, stall_current: float = 0.7) -> None:
        raise NotImplementedError("TODO 3")

    def current(self) -> float:
        raise NotImplementedError("TODO 4")


class PowerBudget:
    """A list of devices that share one power supply."""

    def __init__(self, devices: Optional[List[Device]] = None) -> None:
        raise NotImplementedError("TODO 5: store a NEW list (a copy of `devices`, or empty)")

    def add(self, device: Device) -> None:
        raise NotImplementedError("TODO 6")

    def total_current(self) -> float:
        """Sum of current() over all devices. Notice you don't need to know what kind each one is!"""
        raise NotImplementedError("TODO 7")

    def recommended_supply(self, margin: float = 1.2) -> float:
        """Total current x margin, rounded UP to the next half amp (supplies come in steps).

        >>> PowerBudget([Microcontroller(), Servo("arm")]).recommended_supply()
        1.0
        """
        raise NotImplementedError("TODO 8: math.ceil(x * 2) / 2 rounds up to the next 0.5")


if __name__ == "__main__":
    budget = PowerBudget([Microcontroller()])
    budget.add(LedStrip("canopy strip", pixels=60, brightness=0.5))
    budget.add(Servo("louvre motor"))
    budget.add(Servo("louvre motor 2"))
    for device in budget.devices:
        print("  " + device.describe())
    print(f"Total: {budget.total_current():.2f} A -> buy a 5 V supply of at least "
          f"{budget.recommended_supply():.1f} A")
    print(f"(math.ceil is imported for you: math.ceil(2.3) = {math.ceil(2.3)})")
