"""Exercise 3 - How much is moving? (frame differencing)

Goal: turn movement in front of the camera into one number from 0 (still) to 1 (chaos).
Think of a wall that brightens when a crowd dances, or a sound that swells with movement.
You'll practise: grey-scale images, blurring, subtracting images, thresholds, numpy counting.

The idea (Myron Krueger and others used it in the 1970s): subtract the previous frame
from the current one. Where nothing changed the result is black; where something moved
it is bright.

Check:  uv run pytest modules/03_Input_OpenCV/exercises/tests/test_ex03_motion_detection.py
Run:    uv run python modules/03_Input_OpenCV/exercises/ex03_motion_detection.py --test-pattern
Stuck?  /hint ex03_motion_detection
"""

from __future__ import annotations

import argparse

import cv2
import numpy as np

from bootcamp.camera import open_source, put_label
from bootcamp.mapping import Smoother


def to_gray_blur(frame_bgr: np.ndarray, blur: int = 5) -> np.ndarray:
    """Grey-scale, then a Gaussian blur of size `blur` x `blur` (blur hides camera noise).

    cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY) and cv2.GaussianBlur(gray, (blur, blur), 0)
    """
    raise NotImplementedError("TODO 1")


def motion_mask(previous_gray: np.ndarray, current_gray: np.ndarray, threshold: int = 25) -> np.ndarray:
    """255 where a pixel changed by MORE than `threshold`, else 0.

    cv2.absdiff(a, b) gives the size of the change; then
    _, mask = cv2.threshold(diff, threshold, 255, cv2.THRESH_BINARY)
    """
    raise NotImplementedError("TODO 2")


def activity_level(mask: np.ndarray) -> float:
    """Fraction of the picture that moved: 0.0 .. 1.0.

    np.count_nonzero(mask) counts the white pixels; mask.size is the number of pixels.
    """
    raise NotImplementedError("TODO 3")


def main() -> None:
    parser = argparse.ArgumentParser(description="Measure movement.")
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument("--test-pattern", action="store_true")
    args = parser.parse_args()

    source = open_source(args.camera, test_pattern=args.test_pattern)
    smooth = Smoother(0.85)
    previous = None
    try:
        while True:
            ok, frame = source.read()
            if not ok:
                break
            frame = cv2.flip(frame, 1)
            gray = to_gray_blur(frame)
            if previous is None:
                previous = gray
            mask = motion_mask(previous, gray)
            previous = gray
            activity = smooth(activity_level(mask))
            # A bar along the bottom shows the activity.
            height, width = frame.shape[:2]
            cv2.rectangle(frame, (0, height - 20), (int(width * min(1.0, activity * 5)), height),
                          (0, 200, 255), -1)
            put_label(frame, f"activity {activity:.3f}  (bar x5)")
            cv2.imshow("motion", frame)
            cv2.imshow("motion mask", mask)
            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
    finally:
        source.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
