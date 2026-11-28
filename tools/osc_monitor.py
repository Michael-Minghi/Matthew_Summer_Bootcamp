"""Show the OSC messages arriving on a port - a stethoscope for your network.

    uv run python tools/osc_monitor.py              # listen on port 7000
    uv run python tools/osc_monitor.py --port 7001  # what TouchDesigner sends back

Use it to check that a Python script really sends what you think, before you
start wondering what TouchDesigner is doing. Stop it with Ctrl+C.

Only one program can listen on a port at a time. If TouchDesigner's OSC In CHOP
is already listening on 7000, switch its Active parameter off while you monitor.
"""

from __future__ import annotations

import argparse
import sys
import time
from typing import Dict, Tuple


class LatestValues:
    """Remembers the newest value for every address and prints a summary a few times per second."""

    def __init__(self, interval: float) -> None:
        self.interval = interval
        self.values: Dict[str, Tuple] = {}
        self.count = 0
        self._last_print = 0.0

    def handle(self, address: str, *args) -> None:
        self.values[address] = args
        self.count += 1
        now = time.monotonic()
        if now - self._last_print >= self.interval:
            self._last_print = now
            print(self.summary())

    def summary(self) -> str:
        parts = []
        for address, args in sorted(self.values.items()):
            shown = " ".join(f"{a:.3f}" if isinstance(a, float) else str(a) for a in args)
            parts.append(f"{address} {shown}")
        return f"[{self.count:>7} msgs]  " + "   ".join(parts)


def main() -> int:
    parser = argparse.ArgumentParser(description="Print incoming OSC messages.")
    parser.add_argument("--host", default="127.0.0.1", help="address to listen on (default: this computer)")
    parser.add_argument("--port", type=int, default=7000)
    parser.add_argument("--interval", type=float, default=0.25, help="seconds between summary lines")
    args = parser.parse_args()

    from pythonosc.dispatcher import Dispatcher
    from pythonosc.osc_server import BlockingOSCUDPServer

    latest = LatestValues(args.interval)
    dispatcher = Dispatcher()
    dispatcher.set_default_handler(latest.handle)
    try:
        server = BlockingOSCUDPServer((args.host, args.port), dispatcher)
    except OSError as error:
        print(f"Can't listen on port {args.port}: {error}\n"
              "Another program (often TouchDesigner's OSC In CHOP) is using it. "
              "Turn that off, or try another --port.")
        return 1
    print(f"Listening for OSC on {args.host}:{args.port} - press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print(f"\nStopped after {latest.count} messages.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
