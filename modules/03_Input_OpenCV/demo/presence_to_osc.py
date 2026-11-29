"""Demo: is someone there, and where?   camera -> OpenCV -> OSC -> TouchDesigner

    uv run python modules/03_Input_OpenCV/demo/presence_to_osc.py
    uv run python modules/03_Input_OpenCV/demo/presence_to_osc.py --test-pattern --dry-run   (no camera, no TouchDesigner)

Keys (click the video window first):  q or Esc = quit,  b = re-learn the empty room

It sends these OSC messages to 127.0.0.1:7000 about 30 times a second:
    /presence_amount   0..1  how much of the picture is "someone" (0 = empty room)
    /presence_found    0/1   is there a person-sized shape at all?
    /presence_x        0..1  centre of the biggest shape, left -> right
    /presence_y        0..1  centre of the biggest shape, bottom -> top

How it works - "background subtraction":
    For the first seconds OpenCV learns what the empty room looks like. After that,
    every pixel that looks different from that memory is "foreground" - usually a
    person. We clean up that mask, find the biggest shape and send its centre.
    Step out of the picture when it starts (or press b later) so it learns the room
    without you in it.
"""

from __future__ import annotations

import argparse
from typing import Dict, Optional

import cv2
import numpy as np

from bootcamp.camera import FPSCounter, open_source, put_label
from bootcamp.mapping import Smoother
from bootcamp.osc import DEFAULT_PORT, OscSender

WINDOW = "presence -> OSC   (q = quit, b = re-learn background)"
PROCESS_WIDTH = 320          # analyse a small copy of the picture: much faster, just as good
WARM_UP_FRAMES = 60          # learn the empty room quickly for the first ~2 seconds


def new_subtractor():
    return cv2.createBackgroundSubtractorMOG2(history=600, varThreshold=32, detectShadows=False)


def clean_mask(mask: np.ndarray) -> np.ndarray:
    """Remove speckles (opening) and fill small holes (closing)."""
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    return cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)


def find_presence(mask: np.ndarray, min_area_fraction: float = 0.01) -> Dict[str, Optional[float]]:
    """Measure a black/white mask.

    Returns {"amount": 0..1, "x": 0..1 or None, "y": 0..1 or None}. x and y are the
    centre of the biggest white shape, with y measured UPWARDS (1 = top). Shapes
    smaller than `min_area_fraction` of the picture are ignored as noise.
    """
    height, width = mask.shape[:2]
    amount = float(np.count_nonzero(mask)) / (width * height)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    biggest = max(contours, key=cv2.contourArea, default=None)
    if biggest is None or cv2.contourArea(biggest) < min_area_fraction * width * height:
        return {"amount": amount, "x": None, "y": None}
    moments = cv2.moments(biggest)
    if moments["m00"] == 0:
        return {"amount": amount, "x": None, "y": None}
    cx = moments["m10"] / moments["m00"]
    cy = moments["m01"] / moments["m00"]
    return {"amount": amount, "x": cx / width, "y": 1.0 - cy / height}


def draw(frame: np.ndarray, mask: np.ndarray, presence: dict, fps: float) -> None:
    height, width = frame.shape[:2]
    # Small preview of the mask in the top-right corner
    inset_w, inset_h = width // 4, height // 4
    inset = cv2.cvtColor(cv2.resize(mask, (inset_w, inset_h)), cv2.COLOR_GRAY2BGR)
    frame[10:10 + inset_h, width - inset_w - 10:width - 10] = inset
    if presence["x"] is not None:
        centre = (int(presence["x"] * width), int((1.0 - presence["y"]) * height))
        cv2.circle(frame, centre, 18, (0, 220, 255), 3, cv2.LINE_AA)
        put_label(frame, f"x {presence['x']:.2f}   y {presence['y']:.2f}", row=1)
    put_label(frame, f"amount {presence['amount']:.2f}   {fps:.0f} fps", row=0)
    put_label(frame, "q quit   b re-learn background", row=2, color=(180, 180, 180))


def main() -> None:
    parser = argparse.ArgumentParser(description="Send presence data from the camera over OSC.")
    parser.add_argument("--camera", type=int, default=0, help="camera number (0 = built-in)")
    parser.add_argument("--test-pattern", action="store_true", help="use a fake camera")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--dry-run", action="store_true", help="print instead of sending OSC")
    args = parser.parse_args()

    source = open_source(args.camera, test_pattern=args.test_pattern)
    sender = OscSender(port=args.port, dry_run=args.dry_run)
    print(f"{sender.describe()}. Step out of view for a moment so the room can be learned.")

    subtractor = new_subtractor()
    smooth_amount, smooth_x, smooth_y = Smoother(0.8), Smoother(0.7), Smoother(0.7)
    fps = FPSCounter()
    frame_count = 0
    try:
        while True:
            ok, frame = source.read()
            if not ok:
                print("The camera stopped sending pictures.")
                break
            frame = cv2.flip(frame, 1)  # mirror: moving right moves right on screen
            scale = PROCESS_WIDTH / frame.shape[1]
            small = cv2.GaussianBlur(cv2.resize(frame, None, fx=scale, fy=scale), (5, 5), 0)
            learning_rate = 0.05 if frame_count < WARM_UP_FRAMES else -1  # -1 = OpenCV decides
            mask = clean_mask(subtractor.apply(small, learningRate=learning_rate))
            frame_count += 1

            presence = find_presence(mask)
            messages = {"/presence_amount": smooth_amount(presence["amount"]),
                        "/presence_found": int(presence["x"] is not None)}
            if presence["x"] is not None:
                messages["/presence_x"] = smooth_x(presence["x"])
                messages["/presence_y"] = smooth_y(presence["y"])
            sender.send_many(messages)

            draw(frame, mask, presence, fps.tick())
            cv2.imshow(WINDOW, frame)
            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
            if key == ord("b"):
                subtractor, frame_count = new_subtractor(), 0
                for s in (smooth_amount, smooth_x, smooth_y):
                    s.reset()
                print("Re-learning the background - step out of view.")
    finally:
        source.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
