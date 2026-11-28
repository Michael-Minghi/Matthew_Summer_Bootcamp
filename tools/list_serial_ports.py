"""List the serial ports on this computer and point out the Arduino.

    uv run python tools/list_serial_ports.py

Plug the Arduino in, run this, and use the port name it shows (e.g. COM3) in
the Arduino IDE, in TouchDesigner's Serial DAT, or with --port in our scripts.
Tip: run it once with the Arduino unplugged and once plugged in - the port that
appears is yours.
"""

from __future__ import annotations

import sys

from bootcamp.serial_link import list_ports


def main() -> int:
    ports = list_ports()
    if not ports:
        print("No serial ports found. Is the Arduino plugged in with a DATA cable "
              "(some USB cables only charge)?")
        return 1
    print(f"{'port':<24} {'Arduino?':<9} description")
    for p in ports:
        mark = "yes" if p.likely_arduino else ""
        details = p.description + (f"  [{p.vendor}]" if p.vendor else "")
        print(f"{p.device:<24} {mark:<9} {details}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
