"""Exercise 2 - Stair designer (functions, if/else, a little maths)

Goal: design a comfortable stair for any floor-to-floor height.
You'll practise: writing functions, return values, if/else, booleans, the math module.

Background - Blondel's rule (1675): a stair feels natural when
    2 x riser + going  is about 0.63 m   (comfortable between 0.60 and 0.65 m)
because that matches the length of a human step.

Check:  uv run pytest modules/01_Python/exercises/tests/test_ex02_stairs.py
Run:    uv run python modules/01_Python/exercises/ex02_stairs.py
Stuck?  /hint ex02_stairs
"""

from __future__ import annotations

import math
from typing import Dict


def blondel(riser: float, going: float) -> float:
    """Return 2 x riser + going (all in metres).

    >>> round(blondel(0.17, 0.29), 2)
    0.63
    """
    raise NotImplementedError("TODO 1")


def is_comfortable(riser: float, going: float, low: float = 0.60, high: float = 0.65) -> bool:
    """True if blondel(riser, going) is between `low` and `high` (both included).

    >>> is_comfortable(0.17, 0.29)
    True
    >>> is_comfortable(0.22, 0.30)
    False
    """
    raise NotImplementedError("TODO 2: use your blondel() function")


def risers_needed(floor_to_floor: float, max_riser: float = 0.18) -> int:
    """The smallest whole number of risers so that no riser is taller than `max_riser`.

    >>> risers_needed(3.0)      # 3.0 / 0.18 = 16.7 -> 17 risers
    17
    >>> risers_needed(2.7)      # exactly 15 risers of 0.18
    15

    Hint: math.ceil() rounds UP. Careful - computers store decimals slightly
    inaccurately: in Python, 2.7 / 0.18 gives 15.000000000000002, and rounding
    that up gives 16 (one riser too many). Subtract a tiny tolerance (like 1e-9)
    before rounding up. Try it: print(2.7 / 0.18)
    """
    raise NotImplementedError("TODO 3")


def design_stair(floor_to_floor: float, max_riser: float = 0.18, target: float = 0.63) -> Dict[str, float]:
    """Design a straight stair and return its numbers in a dictionary:

        "risers":      number of risers (int)
        "riser":       height of one riser = floor_to_floor / risers
        "going":       depth of one tread, chosen so 2 x riser + going == target
        "treads":      number of treads = risers - 1  (the top floor is the last "tread")
        "run":         horizontal length of the stair = treads x going
        "comfortable": True/False from is_comfortable()

    >>> s = design_stair(3.0)
    >>> s["risers"], round(s["riser"], 3), round(s["going"], 3)
    (17, 0.176, 0.277)
    """
    raise NotImplementedError("TODO 4: use your other functions")


if __name__ == "__main__":
    for height in (2.7, 3.0, 3.6, 4.5):
        s = design_stair(height)
        print(f"{height:.1f} m: {s['risers']} risers of {s['riser'] * 1000:.0f} mm, "
              f"goings of {s['going'] * 1000:.0f} mm, run {s['run']:.2f} m, "
              f"comfortable: {s['comfortable']}")
