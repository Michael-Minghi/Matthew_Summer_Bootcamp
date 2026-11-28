"""Sending numbers to TouchDesigner (or any other program) with OSC.

OSC (Open Sound Control) is a simple way for programs to send each other
named numbers over the network - even on the same computer. A message has an
*address* that looks like a path, and one or more values:

    /presence_x  0.42

TouchDesigner's OSC In CHOP turns every address into a channel.

Bootcamp conventions (see README.md):
    Python -> TouchDesigner   127.0.0.1 port 7000
    TouchDesigner -> Python   127.0.0.1 port 7001
    Addresses are flat and lower_case: /presence_x, /hand_pinch, ...
    Positions are 0..1, with y pointing UP (1 = top of the camera image).
"""

from __future__ import annotations

import time
from typing import Dict, Mapping, Union

DEFAULT_HOST = "127.0.0.1"   # "this computer"
DEFAULT_PORT = 7000          # Python -> TouchDesigner
REPLY_PORT = 7001            # TouchDesigner -> Python

Number = Union[int, float]


class OscSender:
    """A small wrapper around python-osc's SimpleUDPClient.

    With `dry_run=True` nothing is sent: messages are remembered in `.last`
    and summarised in the terminal about once a second. Use it to test a
    script before TouchDesigner is open.
    """

    def __init__(
        self,
        host: str = DEFAULT_HOST,
        port: int = DEFAULT_PORT,
        dry_run: bool = False,
        quiet: bool = False,
    ) -> None:
        self.host = host
        self.port = port
        self.dry_run = dry_run
        self.quiet = quiet
        self.last: Dict[str, Number] = {}
        self._last_print = 0.0
        self._client = None
        if not dry_run:
            # Imported here so the rest of the module works without python-osc.
            from pythonosc.udp_client import SimpleUDPClient

            self._client = SimpleUDPClient(host, port)

    def send(self, address: str, value: Number) -> None:
        """Send one value to one address, e.g. send("/hand_x", 0.3)."""
        if not address.startswith("/"):
            raise ValueError(f"OSC addresses start with '/', got {address!r}")
        if isinstance(value, bool):
            value = int(value)
        if not isinstance(value, (int, float)):
            raise TypeError(f"OSC value for {address} must be a number, got {type(value).__name__}")
        self.last[address] = value
        if self._client is not None:
            self._client.send_message(address, value)
        self._maybe_print()

    def send_many(self, messages: Mapping[str, Number]) -> None:
        """Send several address -> value pairs at once."""
        for address, value in messages.items():
            self.send(address, value)

    def _maybe_print(self) -> None:
        if self.quiet or not self.dry_run:
            return
        now = time.monotonic()
        if now - self._last_print < 1.0:
            return
        self._last_print = now
        summary = "  ".join(f"{a}={v:.3f}" if isinstance(v, float) else f"{a}={v}"
                            for a, v in sorted(self.last.items()))
        print(f"[dry run, not sending] {summary}")

    def describe(self) -> str:
        if self.dry_run:
            return "OSC dry run (printing instead of sending)"
        return f"sending OSC to {self.host}:{self.port}"
