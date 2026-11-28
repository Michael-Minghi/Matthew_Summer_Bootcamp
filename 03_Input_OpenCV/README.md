# 03 · Input: computer vision with OpenCV and MediaPipe

> The senses: camera → OpenCV / MediaPipe → numbers → OSC to TouchDesigner

**Why this matters for your thesis.** A camera is the cheapest, most flexible sensor you can give a space. With a few lines of code it can tell whether someone is there, where they stand, how much they move, what colour they're holding, or what their hands are doing. Myron Krueger was turning camera images into responsive environments in the 1970s (*VIDEOPLACE*). Today the same ideas run in stage shows, museums and installations, and with the tools in this module you can build them in an afternoon.

Here the job is to turn **pictures into a few meaningful numbers** and send them on. Deciding what those numbers *do* is TouchDesigner's job (module 04).

```mermaid
flowchart LR
  cam["Webcam"] --> cv["OpenCV<br/>presence, colour, motion"]
  cam --> mp["MediaPipe<br/>hand landmarks"]
  cv --> osc["OSC messages<br/>/presence_x 0.42"]
  mp --> osc
  osc --> td["TouchDesigner<br/>(module 04)"]
```

## Software

Everything here is already in this repo's environment (`uv sync`).

| Library | What it does | Docs |
|---|---|---|
| **OpenCV** (`opencv-contrib-python`) | the standard computer-vision toolbox: images, colour, motion, shapes | [opencv.org](https://opencv.org) · [OpenCV-Python tutorials](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html) |
| **MediaPipe** | Google's ready-made trackers for hands, bodies and faces | [Hand Landmarker guide (Python)](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/python) · [overview](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker) |
| **python-osc** | sends numbers to TouchDesigner | [python-osc docs](https://python-osc.readthedocs.io/) |
| **numpy** | images *are* numpy arrays (height × width × 3) | [numpy quickstart](https://numpy.org/doc/stable/user/quickstart.html) |

Our own `bootcamp` library (in `src/bootcamp/`) wraps the fiddly parts: `open_source()` opens a webcam *or* a fake **test pattern** (so you can work without a camera), `HandTracker` wraps MediaPipe, `OscSender` sends OSC.

> [!NOTE]
> MediaPipe's older `mp.solutions.hands` API, still in many online tutorials, **no longer exists** in current MediaPipe versions. This repo uses the current *Tasks* API through `bootcamp.hands`. If a tutorial's code fails on `mp.solutions`, that's why.

## The bootcamp OSC conventions

| | |
|---|---|
| Python → TouchDesigner | `127.0.0.1` port **7000** |
| Addresses | flat, lower-case: `/presence_x`, `/hand_pinch` |
| Values | **0..1**, with **y pointing up** (1 = top of the picture) |
| Check what's being sent | `uv run python tools/osc_monitor.py` in a second terminal |
| No camera? | add `--test-pattern` to any script, or run `uv run python tools/osc_test_sender.py` |

## Two ways to get a body into TouchDesigner

1. **This module's way:** Python + OpenCV/MediaPipe → OSC. You learn how computer vision actually works, you can combine any library, and the same pattern works for anything (Rhino, the web, sound software).
2. **The [MediaPipe TouchDesigner plugin](https://github.com/torinmb/mediapipe-touchdesigner)** by Torin Blankensmith and Dom Scott: GPU-accelerated hand, face and pose tracking *inside* TouchDesigner, with nothing to install. Great for production.

Learn 1 so you understand what's going on; use 2 where it's the quicker route. Knowing both is what makes you good at this.

## Privacy

Cameras in public spaces see people who didn't agree to be filmed. Process images live and don't store them unless you must; never commit photos or videos of people without their consent (`recordings/` is ignored by Git for this reason). It's also a design question worth raising in your thesis.

## Read this

Golan Levin, ["Computer Vision for Artists and Designers: Pedagogic Tools and Techniques for Novice Programmers"](https://flong.com/archive/texts/essays/essay_cvad/index.html) (2006). The classic introduction to exactly the techniques in this module, with a history of camera-based interactive art. Free online.

## In this folder

| Folder | What's inside |
|---|---|
| [`demo/`](demo/) | [`presence_to_osc.py`](demo/presence_to_osc.py): is someone there, and where? (background subtraction) · [`hands_to_osc.py`](demo/hands_to_osc.py): your hand as a controller (MediaPipe). Read [`demo/README.md`](demo/README.md). |
| [`template/`](template/) | [`camera_loop_template.py`](template/camera_loop_template.py): the loop every vision script is built on |
| [`exercises/`](exercises/) | five exercises: camera basics, colour tracking, motion, sending OSC, a pinch switch (tests in `exercises/tests/`) |
