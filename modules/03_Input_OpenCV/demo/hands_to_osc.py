"""Demo: your hand as a controller.   camera -> MediaPipe -> OSC -> TouchDesigner

    uv run python modules/03_Input_OpenCV/demo/hands_to_osc.py
    uv run python modules/03_Input_OpenCV/demo/hands_to_osc.py --dry-run     (no TouchDesigner needed)

The first run downloads MediaPipe's hand model (about 8 MB) into models/.
Keys (click the video window first):  q or Esc = quit

It sends these OSC messages to 127.0.0.1:7000:
    /hand_present   0/1   is a hand in view?
    /hand_x         0..1  index fingertip, left -> right
    /hand_y         0..1  index fingertip, bottom -> top
    /hand_pinch     0..1  0 = thumb and index far apart, 1 = touching

How it works: MediaPipe finds 21 landmarks on the hand (wrist, knuckles,
fingertips). The pinch is the thumb-index gap divided by the size of the palm,
so it works whether your hand is near the camera or far away.
"""

from __future__ import annotations

import argparse
import math

import cv2

from bootcamp.camera import FPSCounter, open_source, put_label
from bootcamp.hands import INDEX_TIP, MIDDLE_MCP, THUMB_TIP, WRIST, Hand, HandTracker, draw_hand
from bootcamp.mapping import Smoother, map_range
from bootcamp.osc import DEFAULT_PORT, OscSender

WINDOW = "hands -> OSC   (q = quit)"


def pinch_amount(hand: Hand, width: int, height: int) -> float:
    """0 = open, 1 = thumb and index touching. Measured in pixels so the picture's shape doesn't matter."""
    def gap(a: int, b: int) -> float:
        (ax, ay), (bx, by) = hand.pixel(a, width, height), hand.pixel(b, width, height)
        return math.hypot(ax - bx, ay - by)

    palm = gap(WRIST, MIDDLE_MCP)
    if palm == 0:
        return 0.0
    ratio = gap(THUMB_TIP, INDEX_TIP) / palm   # about 0.1 when pinched, about 1 when wide open
    return 1.0 - map_range(ratio, 0.15, 0.9)


def main() -> None:
    parser = argparse.ArgumentParser(description="Send hand tracking data over OSC.")
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--dry-run", action="store_true", help="print instead of sending OSC")
    args = parser.parse_args()

    source = open_source(args.camera)
    sender = OscSender(port=args.port, dry_run=args.dry_run)
    print(sender.describe())
    smooth_x, smooth_y, smooth_pinch = Smoother(0.6), Smoother(0.6), Smoother(0.6)
    fps = FPSCounter()
    try:
        with HandTracker(num_hands=1) as tracker:
            while True:
                ok, frame = source.read()
                if not ok:
                    print("The camera stopped sending pictures.")
                    break
                frame = cv2.flip(frame, 1)
                height, width = frame.shape[:2]
                hands = tracker.detect(frame)
                if hands:
                    hand = hands[0]
                    x, y = hand.point(INDEX_TIP)
                    pinch = smooth_pinch(pinch_amount(hand, width, height))
                    sender.send_many({"/hand_present": 1, "/hand_x": smooth_x(x),
                                      "/hand_y": smooth_y(1.0 - y), "/hand_pinch": pinch})
                    draw_hand(frame, hand)
                    put_label(frame, f"{hand.handedness} hand   pinch {pinch:.2f}", row=1)
                else:
                    sender.send("/hand_present", 0)
                    for s in (smooth_x, smooth_y, smooth_pinch):
                        s.reset()
                    put_label(frame, "no hand", row=1, color=(150, 150, 150))
                put_label(frame, f"{fps.tick():.0f} fps", row=0)
                cv2.imshow(WINDOW, frame)
                key = cv2.waitKey(1) & 0xFF
                if key in (ord("q"), 27):
                    break
    finally:
        source.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
