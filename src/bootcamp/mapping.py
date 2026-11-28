"""Turning raw numbers into useful ones.

Sensors and trackers rarely give you numbers in the range you need. A hand
might be at pixel 412, a distance sensor might say 87 cm, and an LED wants a
brightness from 0 to 255. These helpers translate between ranges and calm
down jittery signals.
"""

from __future__ import annotations

from typing import Optional


def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    """Keep `value` between `low` and `high`.

    >>> clamp(1.7)
    1.0
    >>> clamp(-3, 0, 10)
    0
    """
    if low > high:
        raise ValueError("low must not be bigger than high")
    return max(low, min(high, value))


def map_range(
    value: float,
    in_min: float,
    in_max: float,
    out_min: float = 0.0,
    out_max: float = 1.0,
    clamp_output: bool = True,
) -> float:
    """Re-map `value` from one range to another (like Arduino's map()).

    The input range may run "backwards" (in_min > in_max), which flips the
    result - handy when "close" should mean "bright".

    >>> map_range(5, 0, 10)            # halfway through 0..10 -> halfway through 0..1
    0.5
    >>> map_range(0.25, 0, 1, 0, 255)
    63.75
    >>> map_range(150, 0, 100)         # clamped to the output range by default
    1.0
    """
    if in_max == in_min:
        raise ValueError("in_min and in_max must be different")
    t = (value - in_min) / (in_max - in_min)
    if clamp_output:
        t = clamp(t, 0.0, 1.0)
    return out_min + t * (out_max - out_min)


class Smoother:
    """Smooths a jittery signal with an exponential moving average.

    `amount` is how much of the previous value to keep each step:
    0.0 = no smoothing (raw values), 0.9 = very smooth but slower to react.

    >>> s = Smoother(amount=0.5)
    >>> s(10.0)
    10.0
    >>> s(0.0)
    5.0
    """

    def __init__(self, amount: float = 0.8) -> None:
        if not 0.0 <= amount < 1.0:
            raise ValueError("amount must be between 0.0 (inclusive) and 1.0 (exclusive)")
        self.amount = amount
        self.value: Optional[float] = None

    def __call__(self, new_value: float) -> float:
        if self.value is None:
            self.value = float(new_value)
        else:
            self.value = self.amount * self.value + (1.0 - self.amount) * new_value
        return self.value

    def reset(self) -> None:
        """Forget the history (e.g. when a tracked hand disappears)."""
        self.value = None
