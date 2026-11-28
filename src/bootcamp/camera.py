"""Getting pictures in: webcams and a fake "test pattern" camera.

Every camera script in this repo follows the same loop:

    source = open_source(index=0)          # or open_source(test_pattern=True)
    while True:
        ok, frame = source.read()          # frame = a numpy array (height, width, 3) in BGR order
        ...
    source.release()

The TestPattern behaves like a webcam but draws a moving green ball, so you
can develop and test without a camera (or without being in front of it).
"""

from __future__ import annotations

import math
import sys
import time
from typing import Optional, Tuple

import cv2
import numpy as np


class TestPattern:
    """A pretend camera: a green ball drifting across a dark, slightly noisy room."""

    __test__ = False  # tells pytest "this is not a test class" (its name starts with Test)

    def __init__(self, width: int = 640, height: int = 480, fps: float = 30.0,
                 realtime: bool = True) -> None:
        self.width = width
        self.height = height
        self.fps = fps
        self.realtime = realtime  # False = don't wait between frames (used by tests)
        self._start = time.monotonic()
        self._frame_index = 0
        self._rng = np.random.default_rng(seed=7)

    def isOpened(self) -> bool:  # same name as OpenCV's VideoCapture method
        return True

    def read(self) -> Tuple[bool, np.ndarray]:
        t = self._frame_index / self.fps
        self._frame_index += 1
        frame = np.full((self.height, self.width, 3), 30, dtype=np.uint8)
        noise = self._rng.integers(0, 12, size=frame.shape, dtype=np.uint8)
        frame = cv2.add(frame, noise)
        # Lissajous path so the ball visits the whole image.
        x = int(self.width * (0.5 + 0.35 * math.sin(t * 0.9)))
        y = int(self.height * (0.5 + 0.30 * math.sin(t * 1.3 + 1.0)))
        radius = int(min(self.width, self.height) * 0.08)
        cv2.circle(frame, (x, y), radius, (40, 200, 40), thickness=-1)  # BGR green
        cv2.putText(frame, "TEST PATTERN", (12, self.height - 14),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (160, 160, 160), 1, cv2.LINE_AA)
        if self.realtime:  # wait like a real camera, so it runs at `fps` frames per second
            target = self._start + self._frame_index / self.fps
            delay = target - time.monotonic()
            if delay > 0:
                time.sleep(delay)
        return True, frame

    def release(self) -> None:
        pass


def open_camera(index: int = 0, width: Optional[int] = None, height: Optional[int] = None):
    """Open webcam number `index` (0 = the built-in one) and return it.

    On Windows we try DirectShow first because it usually opens much faster
    than the default backend.
    """
    if sys.platform.startswith("win"):
        backends = [cv2.CAP_DSHOW, cv2.CAP_ANY]
    else:
        backends = [cv2.CAP_ANY]
    for backend in backends:
        cap = cv2.VideoCapture(index, backend)
        if cap.isOpened():
            if width:
                cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
            if height:
                cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
            return cap
        cap.release()
    raise RuntimeError(
        f"Could not open camera {index}. Is another program (Zoom, Teams, TouchDesigner) "
        "using it? Try --camera 1, check Windows Settings > Privacy > Camera, "
        "or run with --test-pattern to work without a camera."
    )


def open_source(index: int = 0, test_pattern: bool = False,
                width: Optional[int] = None, height: Optional[int] = None):
    """Return a real webcam, or the TestPattern if `test_pattern` is True."""
    if test_pattern:
        return TestPattern(width or 640, height or 480)
    return open_camera(index, width, height)


class FPSCounter:
    """Measures frames per second, smoothed so the number is readable."""

    def __init__(self) -> None:
        self._last: Optional[float] = None
        self.fps = 0.0

    def tick(self) -> float:
        now = time.monotonic()
        if self._last is not None:
            dt = now - self._last
            if dt > 0:
                instant = 1.0 / dt
                self.fps = instant if self.fps == 0 else 0.9 * self.fps + 0.1 * instant
        self._last = now
        return self.fps


def put_label(frame: np.ndarray, text: str, row: int = 0,
              color: Tuple[int, int, int] = (255, 255, 255)) -> None:
    """Write a line of text in the top-left corner (row 0, 1, 2... stack downwards)."""
    y = 28 + row * 26
    cv2.putText(frame, text, (12, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(frame, text, (12, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 1, cv2.LINE_AA)
