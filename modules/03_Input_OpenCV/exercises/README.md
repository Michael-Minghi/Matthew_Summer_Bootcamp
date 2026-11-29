# 03 · Input: exercises

Each exercise separates **what can be tested** (functions that take a picture or numbers and return a result) from **the camera loop** (which you test by looking). Fill in the functions, run the tests, then run the script.

```powershell
uv run pytest modules/03_Input_OpenCV                                              # all exercise tests
uv run python modules/03_Input_OpenCV/exercises/ex02_colour_tracking.py --test-pattern
```

No webcam, or working on the train? Add `--test-pattern`: a fake camera with a green ball drifting around.

| # | File | You'll learn | Tests | Task |
|---|---|---|---|---|
| 1 | `ex01_camera_basics.py` | images as arrays, BGR, keys, snapshots | look at it | V1 |
| 2 | `ex02_colour_tracking.py` | HSV, masks, contours, centroids | ✓ | V2 |
| 3 | `ex03_motion_detection.py` | frame differencing, thresholds | ✓ | V3 |
| 4 | `ex04_send_osc.py` | normalising, OSC, combining your modules | ✓ | V4 |
| 5 | `ex05_hand_pinch.py` | MediaPipe landmarks, hysteresis | ✓ | V5 |

Exercise 4 imports your functions from exercises 2 and 3, so finish those first.

**Stuck?** `/hint ex02_colour_tracking`. OpenCV's own [Python tutorials](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html) cover each function used here, under *Image Processing in OpenCV* (colour spaces, thresholding, contours).
