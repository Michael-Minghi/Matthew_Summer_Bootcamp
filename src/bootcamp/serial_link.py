"""Talking to an Arduino over USB (serial).

The Arduino and the computer exchange short lines of text, one message per
line, in the form KEY,VALUE - for example:

    computer -> Arduino:   L,128     (LED brightness 0..255)
                           S,90      (servo angle 0..180)
    Arduino -> computer:   P,512     (potentiometer 0..1023)
                           D,87      (distance in cm, -1 = nothing in range)

This is the bootcamp's "serial protocol". TouchDesigner speaks it too (see
04_Interaction_TouchDesigner), so the same Arduino sketch works with Python
and with TouchDesigner.

Only ONE program can use a serial port at a time: close the Arduino IDE's
Serial Monitor before running a Python script or TouchDesigner, and vice versa.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import List, Optional, Tuple

BAUD_RATE = 115200

# USB vendor IDs that usually mean "this is an Arduino or an Arduino clone".
KNOWN_USB_VENDORS = {
    0x2341: "Arduino",
    0x2A03: "Arduino",
    0x1A86: "CH340 USB chip (common on clone boards)",
    0x0403: "FTDI USB chip",
    0x10C4: "Silicon Labs CP210x USB chip",
    0x239A: "Adafruit",
}


def format_message(key: str, value: float) -> str:
    """Build one protocol line, e.g. format_message("L", 127.6) -> "L,128\\n"."""
    if len(key) != 1 or not key.isalpha():
        raise ValueError(f"key must be a single letter, got {key!r}")
    return f"{key.upper()},{int(round(value))}\n"


def parse_message(line: str) -> Optional[Tuple[str, float]]:
    """Read one protocol line. Returns (key, value), or None if it isn't valid.

    >>> parse_message("D,87")
    ('D', 87.0)
    >>> parse_message("hello") is None
    True
    """
    key, comma, value = line.strip().partition(",")
    if not comma or len(key) != 1 or not key.isalpha():
        return None
    try:
        return key.upper(), float(value)
    except ValueError:
        return None


@dataclass
class PortInfo:
    device: str        # e.g. "COM3" on Windows, "/dev/cu.usbmodem1101" on a Mac
    description: str
    vendor: str        # who made the USB chip, if we recognise it
    likely_arduino: bool


def list_ports() -> List[PortInfo]:
    """List the serial ports on this computer, best guesses first."""
    from serial.tools import list_ports as serial_list_ports

    ports = []
    for p in serial_list_ports.comports():
        vendor = KNOWN_USB_VENDORS.get(p.vid or -1, "")
        likely = bool(vendor) or "arduino" in (p.description or "").lower()
        ports.append(PortInfo(p.device, p.description or "", vendor, likely))
    ports.sort(key=lambda info: (not info.likely_arduino, info.device))
    return ports


def find_arduino_port() -> Optional[str]:
    """Return the first port that looks like an Arduino, or None."""
    for info in list_ports():
        if info.likely_arduino:
            return info.device
    return None


class ArduinoLink:
    """An open connection to an Arduino.

        with ArduinoLink() as arduino:      # finds the port automatically
            arduino.send("L", 255)
            for key, value in arduino.read_messages():
                print(key, value)
    """

    def __init__(self, port: Optional[str] = None, baud: int = BAUD_RATE,
                 serial_port=None, reset_wait: float = 2.0) -> None:
        """Open `port` (e.g. "COM3"). `serial_port` lets tests pass in a fake port."""
        self._buffer = ""
        if serial_port is not None:
            self._serial = serial_port
            self.port = getattr(serial_port, "port", "fake")
            return
        import serial  # pyserial

        port = port or find_arduino_port()
        if port is None:
            raise RuntimeError(
                "No Arduino found. Is it plugged in? Run `uv run python tools/list_serial_ports.py` "
                "to see all ports, then pass --port COM3 (or whatever yours is called)."
            )
        self.port = port
        self._serial = serial.Serial(port, baud, timeout=0)
        # Most boards restart when a program opens the port; give them a moment.
        time.sleep(reset_wait)

    def send(self, key: str, value: float) -> None:
        self._serial.write(format_message(key, value).encode("ascii"))

    def read_messages(self) -> List[Tuple[str, float]]:
        """Return all complete messages received since the last call (never waits)."""
        waiting = getattr(self._serial, "in_waiting", 0)
        if waiting:
            self._buffer += self._serial.read(waiting).decode("ascii", errors="ignore")
        *complete, self._buffer = self._buffer.split("\n")
        messages = []
        for line in complete:
            parsed = parse_message(line)
            if parsed is not None:
                messages.append(parsed)
        return messages

    def close(self) -> None:
        self._serial.close()

    def __enter__(self) -> "ArduinoLink":
        return self

    def __exit__(self, *exc) -> None:
        self.close()
