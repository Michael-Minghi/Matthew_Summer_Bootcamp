"""Hand tracking with Google's MediaPipe "Hand Landmarker".

MediaPipe finds up to N hands in a picture and returns 21 landmarks per hand
(the wrist, each knuckle and each fingertip). Coordinates are *normalised*:
x and y go from 0 to 1 across the image, so they don't depend on resolution.

    from bootcamp.hands import HandTracker, INDEX_TIP
    with HandTracker() as tracker:
        hands = tracker.detect(frame)          # a list of Hand objects
        if hands:
            x, y = hands[0].point(INDEX_TIP)   # 0..1, y measured from the TOP

The model file (about 8 MB) is downloaded once into the repo's models/ folder,
which Git ignores.

Note: MediaPipe's older `mp.solutions` API no longer exists in recent versions;
this module uses the current "Tasks" API.
"""

from __future__ import annotations

import time
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Sequence, Tuple

import cv2
import numpy as np

# The 21 landmark numbers (see the diagram in the MediaPipe docs).
WRIST = 0
THUMB_CMC, THUMB_MCP, THUMB_IP, THUMB_TIP = 1, 2, 3, 4
INDEX_MCP, INDEX_PIP, INDEX_DIP, INDEX_TIP = 5, 6, 7, 8
MIDDLE_MCP, MIDDLE_PIP, MIDDLE_DIP, MIDDLE_TIP = 9, 10, 11, 12
RING_MCP, RING_PIP, RING_DIP, RING_TIP = 13, 14, 15, 16
PINKY_MCP, PINKY_PIP, PINKY_DIP, PINKY_TIP = 17, 18, 19, 20

# Which landmarks to join with lines when drawing a hand (same as MediaPipe's list).
HAND_CONNECTIONS: Tuple[Tuple[int, int], ...] = (
    (0, 1), (1, 5), (5, 9), (9, 13), (13, 17), (0, 17),   # palm
    (1, 2), (2, 3), (3, 4),                               # thumb
    (5, 6), (6, 7), (7, 8),                               # index finger
    (9, 10), (10, 11), (11, 12),                          # middle finger
    (13, 14), (14, 15), (15, 16),                         # ring finger
    (17, 18), (18, 19), (19, 20),                         # pinky
)

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MODEL_PATH = REPO_ROOT / "models" / "hand_landmarker.task"
MODEL_URLS = (
    # Current location given in Google's Hand Landmarker documentation.
    "https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full/resolve/main/hand_landmarker.task",
    # Older official location, kept as a fallback.
    "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/latest/hand_landmarker.task",
)


def ensure_model(path: Optional[Path] = None) -> Path:
    """Return the path to the hand model, downloading it the first time."""
    path = Path(path) if path else DEFAULT_MODEL_PATH
    if path.exists() and path.stat().st_size > 0:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    errors = []
    for url in MODEL_URLS:
        try:
            print(f"Downloading the hand model (one time only) from\n  {url}")
            urllib.request.urlretrieve(url, path)
            if path.stat().st_size > 0:
                print(f"Saved to {path}")
                return path
        except Exception as error:  # network problems, moved files...
            errors.append(f"{url}: {error}")
            if path.exists():
                path.unlink()
    raise RuntimeError(
        "Could not download hand_landmarker.task. Download it in your browser from the "
        "MediaPipe Hand Landmarker docs and save it as:\n  " + str(path) + "\n\nDetails:\n  "
        + "\n  ".join(errors)
    )


@dataclass
class Hand:
    """One detected hand."""

    landmarks: List[Tuple[float, float, float]]  # 21 x (x, y, z), x/y normalised 0..1
    handedness: str                               # "Left" or "Right"
    score: float                                  # how confident MediaPipe is (0..1)

    def point(self, index: int) -> Tuple[float, float]:
        """(x, y) of one landmark, normalised 0..1 with y measured from the TOP of the image."""
        x, y, _ = self.landmarks[index]
        return x, y

    def pixel(self, index: int, width: int, height: int) -> Tuple[int, int]:
        """(x, y) of one landmark in pixels, for drawing."""
        x, y = self.point(index)
        return int(x * width), int(y * height)


class HandTracker:
    """Finds hands in video frames.

    Feed it frames that are already mirrored (cv2.flip(frame, 1)) so it feels
    like a mirror and "Left"/"Right" match your real hands.
    """

    def __init__(self, num_hands: int = 1, model_path: Optional[Path] = None,
                 min_detection_confidence: float = 0.5,
                 min_presence_confidence: float = 0.5,
                 min_tracking_confidence: float = 0.5) -> None:
        import mediapipe as mp
        from mediapipe.tasks.python import BaseOptions, vision

        self._mp = mp
        options = vision.HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=str(ensure_model(model_path))),
            running_mode=vision.RunningMode.VIDEO,
            num_hands=num_hands,
            min_hand_detection_confidence=min_detection_confidence,
            min_hand_presence_confidence=min_presence_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )
        self._landmarker = vision.HandLandmarker.create_from_options(options)
        self._last_timestamp_ms = -1

    def detect(self, frame_bgr: np.ndarray, timestamp_ms: Optional[int] = None) -> List[Hand]:
        """Return the hands found in one BGR frame (as given by OpenCV)."""
        rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        image = self._mp.Image(image_format=self._mp.ImageFormat.SRGB, data=rgb)
        if timestamp_ms is None:
            timestamp_ms = int(time.monotonic() * 1000)
        # VIDEO mode needs timestamps that always increase.
        timestamp_ms = max(timestamp_ms, self._last_timestamp_ms + 1)
        self._last_timestamp_ms = timestamp_ms
        result = self._landmarker.detect_for_video(image, timestamp_ms)
        hands = []
        for i, landmarks in enumerate(result.hand_landmarks):
            label, score = "?", 0.0
            if result.handedness and i < len(result.handedness) and result.handedness[i]:
                category = result.handedness[i][0]
                label, score = category.category_name, category.score
            hands.append(Hand([(lm.x, lm.y, lm.z) for lm in landmarks], label, score))
        return hands

    def close(self) -> None:
        self._landmarker.close()

    def __enter__(self) -> "HandTracker":
        return self

    def __exit__(self, *exc) -> None:
        self.close()


def draw_hand(frame: np.ndarray, hand: Hand, color: Tuple[int, int, int] = (0, 220, 255),
              highlight: Sequence[int] = (THUMB_TIP, INDEX_TIP)) -> None:
    """Draw the hand's skeleton onto `frame` (in place)."""
    height, width = frame.shape[:2]
    points = [hand.pixel(i, width, height) for i in range(len(hand.landmarks))]
    for start, end in HAND_CONNECTIONS:
        cv2.line(frame, points[start], points[end], color, 2, cv2.LINE_AA)
    for i, p in enumerate(points):
        radius = 7 if i in highlight else 3
        cv2.circle(frame, p, radius, (255, 255, 255), -1, cv2.LINE_AA)
