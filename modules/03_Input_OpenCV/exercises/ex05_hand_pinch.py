"""Exercise 5 - A pinch switch (hand tracking + hysteresis)

Goal: turn your thumb and index finger into a reliable on/off switch - say, to fire a cue
in a performance. You'll practise: using a big library (MediaPipe) through our small
wrapper, geometry with tuples, and HYSTERESIS - the trick that stops switches flickering.

Hysteresis: if "on" meant simply pinch > 0.7, a value wobbling around 0.7 would flicker
on/off/on/off. Instead: switch ON above 0.8, but only switch OFF again below 0.6.
Every thermostat, every light sensor in an installation, every good interaction uses this.

Check:  uv run pytest modules/03_Input_OpenCV/exercises/tests/test_ex05_hand_pinch.py
Run:    uv run python modules/03_Input_OpenCV/exercises/ex05_hand_pinch.py
        (first run downloads the hand model, ~8 MB)
Stuck?  /hint ex05_hand_pinch
"""

from __future__ import annotations

import argparse
import math
from typing import Tuple

import cv2

from bootcamp.camera import open_source, put_label
from bootcamp.hands import INDEX_TIP, MIDDLE_MCP, THUMB_TIP, WRIST, HandTracker, draw_hand
from bootcamp.mapping import map_range

Point = Tuple[float, float]


def distance(a: Point, b: Point) -> float:
    """Straight-line distance between two (x, y) points (Pythagoras, or math.hypot)."""
    raise NotImplementedError("TODO 1")


def pinch_amount(thumb_tip: Point, index_tip: Point, wrist: Point, middle_mcp: Point) -> float:
    """0.0 = wide open .. 1.0 = thumb touching index.

    1. palm = distance(wrist, middle_mcp)   (the palm size: makes it work near and far)
    2. ratio = distance(thumb_tip, index_tip) / palm   (about 0.15 pinched, 0.9 open)
    3. return 1 - map_range(ratio, 0.15, 0.9)          (map_range clamps to 0..1)
    If palm is 0, return 0.0 (avoid dividing by zero).
    """
    raise NotImplementedError("TODO 2")


def update_switch(is_on: bool, amount: float, on_above: float = 0.8, off_below: float = 0.6) -> bool:
    """Hysteresis: return the switch's NEW state.

    If it is off, it turns on only when amount > on_above.
    If it is on, it turns off only when amount < off_below.
    Otherwise it stays as it was.
    """
    raise NotImplementedError("TODO 3")


def main() -> None:
    parser = argparse.ArgumentParser(description="Pinch switch.")
    parser.add_argument("--camera", type=int, default=0)
    args = parser.parse_args()

    source = open_source(args.camera)
    switch_on = False
    try:
        with HandTracker() as tracker:
            while True:
                ok, frame = source.read()
                if not ok:
                    break
                frame = cv2.flip(frame, 1)
                height, width = frame.shape[:2]
                hands = tracker.detect(frame)
                if hands:
                    hand = hands[0]
                    px = {i: hand.pixel(i, width, height) for i in (THUMB_TIP, INDEX_TIP, WRIST, MIDDLE_MCP)}
                    amount = pinch_amount(px[THUMB_TIP], px[INDEX_TIP], px[WRIST], px[MIDDLE_MCP])
                    was_on = switch_on
                    switch_on = update_switch(switch_on, amount)
                    if switch_on and not was_on:
                        print("CLICK - this is where a cue would fire")
                    draw_hand(frame, hand, color=(0, 255, 0) if switch_on else (0, 160, 255))
                    put_label(frame, f"pinch {amount:.2f}   switch {'ON' if switch_on else 'off'}")
                cv2.imshow("pinch switch", frame)
                key = cv2.waitKey(1) & 0xFF
                if key in (ord("q"), 27):
                    break
    finally:
        source.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
