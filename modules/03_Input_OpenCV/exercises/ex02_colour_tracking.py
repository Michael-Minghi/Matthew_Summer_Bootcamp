"""Exercise 2 - Track a coloured object

Goal: follow a brightly coloured object (a green post-it, a tennis ball...) around the room.
This is the oldest trick in interactive art: give the performer a coloured prop.
You'll practise: colour spaces (HSV), masks, contours, centroids - and testable functions.

Why HSV? In BGR, "green" changes completely when the light changes. HSV splits a
colour into Hue (which colour, 0..179 in OpenCV), Saturation (how strong) and Value
(how bright), so "green" stays roughly the same hue in sun or shade.

Check:  uv run pytest modules/03_Input_OpenCV/exercises/tests/test_ex02_colour_tracking.py
Run:    uv run python modules/03_Input_OpenCV/exercises/ex02_colour_tracking.py --test-pattern
        uv run python modules/03_Input_OpenCV/exercises/ex02_colour_tracking.py
        Click on your object in the window: the terminal prints its HSV values, so you
        can adjust LOWER and UPPER below to match your prop.
Stuck?  /hint ex02_colour_tracking
"""

from __future__ import annotations

import argparse
from typing import Optional, Tuple

import cv2
import numpy as np

from bootcamp.camera import open_source, put_label

# A wide "green" range in OpenCV's HSV (hue 0..179). Tune these for your object.
LOWER = (40, 80, 60)
UPPER = (85, 255, 255)


def make_mask(frame_bgr: np.ndarray, lower: Tuple[int, int, int], upper: Tuple[int, int, int]) -> np.ndarray:
    """Return a mask: 255 where the pixel's HSV colour is inside [lower, upper], else 0.

    Two OpenCV calls: cv2.cvtColor(frame, cv2.COLOR_BGR2HSV), then cv2.inRange(hsv, lower, upper).
    (inRange wants numpy arrays: np.array(lower), np.array(upper).)
    """
    raise NotImplementedError("TODO 1")


def largest_blob_centre(mask: np.ndarray, min_area: float = 100) -> Optional[Tuple[float, float]]:
    """Centre (x, y) in pixels of the biggest white shape in the mask, or None.

    Steps:
      1. contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
      2. pick the contour with the largest cv2.contourArea(...)
      3. if there is none, or it is smaller than min_area, return None
      4. m = cv2.moments(contour); centre = (m["m10"] / m["m00"], m["m01"] / m["m00"])
    """
    raise NotImplementedError("TODO 2")


def main() -> None:
    parser = argparse.ArgumentParser(description="Track a coloured object.")
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument("--test-pattern", action="store_true")
    args = parser.parse_args()

    source = open_source(args.camera, test_pattern=args.test_pattern)
    latest = {"frame": None}

    def on_click(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN and latest["frame"] is not None:
            hsv = cv2.cvtColor(latest["frame"], cv2.COLOR_BGR2HSV)
            print(f"HSV at ({x}, {y}): {tuple(int(v) for v in hsv[y, x])}")

    cv2.namedWindow("colour tracking")
    cv2.setMouseCallback("colour tracking", on_click)
    try:
        while True:
            ok, frame = source.read()
            if not ok:
                break
            frame = cv2.flip(frame, 1)
            latest["frame"] = frame.copy()
            mask = make_mask(frame, LOWER, UPPER)
            centre = largest_blob_centre(mask)
            if centre is not None:
                cv2.circle(frame, (int(centre[0]), int(centre[1])), 20, (0, 0, 255), 3)
                put_label(frame, f"x {centre[0]:.0f}  y {centre[1]:.0f}")
            else:
                put_label(frame, "nothing found - click your object to see its HSV")
            cv2.imshow("colour tracking", frame)
            cv2.imshow("mask", mask)
            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
    finally:
        source.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
