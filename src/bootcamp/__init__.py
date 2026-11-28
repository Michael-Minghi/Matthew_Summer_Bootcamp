"""bootcamp - the small shared library for this repository.

Other people's libraries (numpy, OpenCV, MediaPipe...) do the heavy lifting.
This package holds the glue code that several of our own scripts need, so it
is written once and imported everywhere:

    from bootcamp.mapping import map_range, Smoother   # numbers -> useful ranges
    from bootcamp.camera import open_source            # webcam or a fake test pattern
    from bootcamp.osc import OscSender                 # Python -> TouchDesigner
    from bootcamp.hands import HandTracker             # MediaPipe hand tracking
    from bootcamp.serial_link import ArduinoLink       # Python <-> Arduino

`uv sync` installs this folder into the project's environment in "editable"
mode: when you change a file here, every script sees the change right away.
"""

__version__ = "0.1.0"
