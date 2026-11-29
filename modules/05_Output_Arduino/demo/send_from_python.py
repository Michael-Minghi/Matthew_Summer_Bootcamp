"""Talk to the serial_bridge sketch from Python - the simplest "computer -> Arduino" test.

    uv run python modules/05_Output_Arduino/demo/send_from_python.py                 # finds the Arduino itself
    uv run python modules/05_Output_Arduino/demo/send_from_python.py --port COM4
    uv run python modules/05_Output_Arduino/demo/send_from_python.py --key S --high 180   # move the servo instead

It sends a slow wave (the LED breathes) and prints the sensor messages coming back.
Close the Arduino IDE's Serial Monitor first: only one program can use the port.
Stop it with Ctrl+C.
"""

from __future__ import annotations

import argparse
import math
import time

from bootcamp.serial_link import ArduinoLink


def main() -> None:
    parser = argparse.ArgumentParser(description="Send a wave to the Arduino, print what comes back.")
    parser.add_argument("--port", help="e.g. COM3 (default: find it automatically)")
    parser.add_argument("--key", default="L", help="protocol key to send (L = LED, S = servo)")
    parser.add_argument("--low", type=float, default=0)
    parser.add_argument("--high", type=float, default=255)
    parser.add_argument("--period", type=float, default=3.0, help="seconds per wave")
    parser.add_argument("--rate", type=float, default=30.0, help="messages per second")
    args = parser.parse_args()

    with ArduinoLink(args.port) as arduino:
        print(f"Connected to {arduino.port}. Sending {args.key} between {args.low:g} and {args.high:g}. Ctrl+C to stop.")
        start = time.monotonic()
        last_print = 0.0
        latest = {}
        try:
            while True:
                t = time.monotonic() - start
                wave = (math.sin(2 * math.pi * t / args.period) + 1) / 2      # 0..1
                arduino.send(args.key, args.low + wave * (args.high - args.low))
                for key, value in arduino.read_messages():
                    latest[key] = value
                if t - last_print > 0.5:
                    last_print = t
                    received = "  ".join(f"{k}={v:g}" for k, v in sorted(latest.items())) or "(nothing yet)"
                    print(f"sent {args.key}={args.low + wave * (args.high - args.low):5.0f}   received: {received}")
                time.sleep(1.0 / args.rate)
        except KeyboardInterrupt:
            arduino.send(args.key, args.low)
            print("\nStopped.")


if __name__ == "__main__":
    main()
