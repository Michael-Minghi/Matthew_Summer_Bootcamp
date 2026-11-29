"""Template: the camera loop that every interactive vision script is built on.

    uv run python modules/03_Input_OpenCV/template/camera_loop_template.py
    uv run python modules/03_Input_OpenCV/template/camera_loop_template.py --test-pattern

Copy this file, rename it, and fill in the three TODO sections.
The shape never changes:

    open the camera  ->  loop: read, analyse, send, draw, show, keys  ->  clean up
"""

from __future__ import annotations

import argparse

import cv2
import numpy as np

from bootcamp.camera import FPSCounter, open_source, put_label
from bootcamp.osc import DEFAULT_PORT, OscSender

WINDOW = "my camera sketch (q = quit)"


def analyse(frame: np.ndarray) -> dict:
    """TODO 1: look at the picture and return numbers about it.

    Keep this function free of drawing and sending - that makes it easy to test.
    Example below: the average brightness, 0 (black) .. 1 (white).
    """
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return {"brightness": float(gray.mean()) / 255.0}


def to_messages(result: dict) -> dict:
    """TODO 2: decide which OSC addresses to send (flat names, values 0..1)."""
    return {"/brightness": result["brightness"]}


def draw(frame: np.ndarray, result: dict, fps: float) -> None:
    """TODO 3: draw what the computer 'sees' so you can check it is right."""
    put_label(frame, f"brightness {result['brightness']:.2f}   {fps:.0f} fps")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument("--test-pattern", action="store_true")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    source = open_source(args.camera, test_pattern=args.test_pattern)
    sender = OscSender(port=args.port, dry_run=args.dry_run)
    fps = FPSCounter()
    try:
        while True:
            ok, frame = source.read()          # 1. read
            if not ok:
                break
            frame = cv2.flip(frame, 1)          #    mirror, so it feels natural
            result = analyse(frame)            # 2. analyse
            sender.send_many(to_messages(result))  # 3. send
            draw(frame, result, fps.tick())    # 4. draw
            cv2.imshow(WINDOW, frame)          # 5. show
            key = cv2.waitKey(1) & 0xFF        # 6. keys (also lets the window refresh)
            if key in (ord("q"), 27):
                break
    finally:
        source.release()                       # 7. always clean up, even after an error
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
