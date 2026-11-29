"""Exercise 1 - Camera basics (no tests: you check this one with your eyes)

Goal: get comfortable with the camera loop and with how OpenCV stores pictures.
You'll practise: running a script with options, numpy image arrays, keyboard input.

Run it:
    uv run python modules/03_Input_OpenCV/exercises/ex01_camera_basics.py
    uv run python modules/03_Input_OpenCV/exercises/ex01_camera_basics.py --test-pattern   (no webcam)

A picture in OpenCV is a numpy array of shape (height, width, 3).
The 3 numbers per pixel are Blue, Green, Red (yes, BGR, not RGB), each 0..255.

Tasks - do them in order, run the script after each one:
  1. Run it. Print the frame's shape once at the start (look for TODO 1).
  2. Make "m" toggle the mirror on and off (TODO 2). Which feels more natural, and why?
  3. Make "g" toggle grey-scale (TODO 3). Hint: cv2.cvtColor(..., cv2.COLOR_BGR2GRAY),
     then back to 3 channels with cv2.COLOR_GRAY2BGR so the labels can stay coloured.
  4. Make "s" save a snapshot into the recordings/ folder (TODO 4). It's ignored by Git - why
     is that a good idea for photos of people?
  5. Print the colour of the pixel in the centre of the picture (TODO 5). Hold up something
     red, then something blue. Does BGR make sense now?
Done when: all five work, and you've written one line about BGR in your logbook.
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import cv2

from bootcamp.camera import FPSCounter, open_source, put_label

RECORDINGS = Path(__file__).resolve().parents[3] / "recordings"  # the repo root's recordings/ (ignored by Git)


def main() -> None:
    parser = argparse.ArgumentParser(description="Camera basics.")
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument("--test-pattern", action="store_true")
    args = parser.parse_args()

    source = open_source(args.camera, test_pattern=args.test_pattern)
    fps = FPSCounter()
    mirror, grey = True, False
    first = True
    try:
        while True:
            ok, frame = source.read()
            if not ok:
                break
            if first:
                # TODO 1: print(frame.shape) - what do the three numbers mean?
                first = False
            if mirror:
                frame = cv2.flip(frame, 1)
            if grey:
                pass  # TODO 3: convert to grey and back to 3 channels

            # TODO 5: height, width = frame.shape[:2]; print the BGR value at the centre
            #         (frame[row, column]) - but only every 30 frames, or it floods the terminal.

            put_label(frame, f"{fps.tick():.0f} fps   mirror={mirror}   grey={grey}")
            put_label(frame, "q quit  m mirror  g grey  s snapshot", row=1, color=(180, 180, 180))
            cv2.imshow("camera basics", frame)

            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
            # TODO 2: if key == ord("m"): flip the value of `mirror`  (hint: not)
            # TODO 3: same for "g" and `grey`
            # TODO 4: if key == ord("s"): make RECORDINGS (mkdir), then
            #         cv2.imwrite(str(RECORDINGS / f"snapshot_{int(time.time())}.png"), frame)
    finally:
        source.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
