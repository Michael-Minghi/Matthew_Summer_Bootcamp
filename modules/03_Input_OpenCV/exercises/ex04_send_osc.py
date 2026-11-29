"""Exercise 4 - Send your measurements to TouchDesigner (OSC)

Goal: connect your colour tracker (ex02) and motion meter (ex03) to the outside world.
You'll practise: importing your own modules, dictionaries, normalising numbers, OSC.

Positions in pixels are useless to TouchDesigner (they change with camera resolution),
so we send NORMALISED values: 0..1 across the picture, with y pointing UP
(1 = top), like in Rhino and TouchDesigner.

Check:  uv run pytest modules/03_Input_OpenCV/exercises/tests/test_ex04_send_osc.py
Run - you need TWO terminals (VS Code: the split-terminal button):
    terminal 1:  uv run python tools/osc_monitor.py
    terminal 2:  uv run python modules/03_Input_OpenCV/exercises/ex04_send_osc.py --test-pattern
Terminal 1 should show /prop_x, /prop_y, /prop_found and /activity arriving.
Then close the monitor and open TouchDesigner (modules/04_Interaction_TouchDesigner/exercises/ex03).
Stuck?  /hint ex04_send_osc
"""

from __future__ import annotations

import argparse
from typing import Dict, Optional, Tuple

import cv2

from bootcamp.camera import open_source, put_label
from bootcamp.mapping import Smoother
from bootcamp.osc import DEFAULT_PORT, OscSender

# Your own functions from the earlier exercises (they live next to this file):
from ex02_colour_tracking import LOWER, UPPER, largest_blob_centre, make_mask
from ex03_motion_detection import activity_level, motion_mask, to_gray_blur


def make_messages(centre: Optional[Tuple[float, float]], width: int, height: int,
                  activity: float) -> Dict[str, float]:
    """Build the OSC messages for one frame.

    Always include:  "/activity": activity  and  "/prop_found": 1 or 0
    When centre is not None, also include:
        "/prop_x": x / width            (0 = left, 1 = right)
        "/prop_y": 1 - y / height       (0 = bottom, 1 = top)

    >>> make_messages((320, 120), 640, 480, 0.1)
    {'/activity': 0.1, '/prop_found': 1, '/prop_x': 0.5, '/prop_y': 0.75}
    """
    raise NotImplementedError("TODO")


def main() -> None:
    parser = argparse.ArgumentParser(description="Colour + motion -> OSC.")
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument("--test-pattern", action="store_true")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    source = open_source(args.camera, test_pattern=args.test_pattern)
    sender = OscSender(port=args.port, dry_run=args.dry_run)
    print(sender.describe())
    smooth = Smoother(0.85)
    previous = None
    try:
        while True:
            ok, frame = source.read()
            if not ok:
                break
            frame = cv2.flip(frame, 1)
            height, width = frame.shape[:2]
            gray = to_gray_blur(frame)
            previous = gray if previous is None else previous
            activity = smooth(activity_level(motion_mask(previous, gray)))
            previous = gray
            centre = largest_blob_centre(make_mask(frame, LOWER, UPPER))
            sender.send_many(make_messages(centre, width, height, activity))
            if centre is not None:
                cv2.circle(frame, (int(centre[0]), int(centre[1])), 20, (0, 0, 255), 3)
            put_label(frame, f"activity {activity:.3f}   sending to port {args.port}")
            cv2.imshow("send osc", frame)
            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
    finally:
        source.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
