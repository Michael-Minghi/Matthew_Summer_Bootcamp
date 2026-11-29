"""Send fake sensor data to TouchDesigner - so you can build the TouchDesigner side
without standing in front of a camera.

    uv run python tools/osc_test_sender.py            # 30 messages per second to port 7000
    uv run python tools/osc_test_sender.py --dry-run  # print instead of sending

It sends the same addresses as the real demos in modules/03_Input_OpenCV/demo, with
values that drift smoothly like a person walking around:

    /presence_amount  /presence_x  /presence_y
    /hand_present     /hand_x      /hand_y      /hand_pinch
"""

from __future__ import annotations

import argparse
import math
import sys
import time

from bootcamp.osc import DEFAULT_PORT, OscSender


def fake_values(t: float) -> dict:
    """Smooth, repeating values between 0 and 1 for time t (in seconds)."""
    hand_visible = math.sin(t * 0.4) > -0.6          # the hand "leaves" now and then
    return {
        "/presence_amount": 0.5 + 0.5 * math.sin(t * 0.5),
        "/presence_x": 0.5 + 0.4 * math.sin(t * 0.3),
        "/presence_y": 0.5 + 0.2 * math.sin(t * 0.7),
        "/hand_present": int(hand_visible),
        "/hand_x": 0.5 + 0.35 * math.sin(t * 0.9),
        "/hand_y": 0.5 + 0.35 * math.cos(t * 0.6),
        "/hand_pinch": 0.5 + 0.5 * math.sin(t * 2.0),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Send smooth fake data over OSC.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--rate", type=float, default=30.0, help="messages per second per address")
    parser.add_argument("--dry-run", action="store_true", help="print instead of sending")
    args = parser.parse_args()

    sender = OscSender(args.host, args.port, dry_run=args.dry_run)
    print(f"{sender.describe()} - press Ctrl+C to stop.")
    start = time.monotonic()
    next_note = start
    try:
        while True:
            now = time.monotonic()
            sender.send_many(fake_values(now - start))
            if not args.dry_run and now >= next_note:
                print(f"still sending... ({now - start:.0f} s)")
                next_note = now + 5.0
            time.sleep(1.0 / args.rate)
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
