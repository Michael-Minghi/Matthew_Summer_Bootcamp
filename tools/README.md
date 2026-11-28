# tools

> Helper scripts: setup check, OSC monitor and test sender, serial port finder, README map updater

Run them from the repo folder with `uv run python tools/<name>.py`. Each one explains itself with `--help`.

| Tool | What it does | Typical use |
|---|---|---|
| [`check_setup.py`](check_setup.py) | checks Python, the libraries, Git, uv, the apps, the Arduino and (with `--camera`) the webcam. Every problem comes with a fix. | the first day, and whenever something seems broken |
| [`osc_monitor.py`](osc_monitor.py) | prints the OSC messages arriving on a port (default 7000): a stethoscope for your network | "is my script really sending?" `--port 7001` shows what TouchDesigner sends back |
| [`osc_test_sender.py`](osc_test_sender.py) | sends smooth fake presence and hand data, like the camera demos would | build the TouchDesigner side without standing in front of a camera |
| [`list_serial_ports.py`](list_serial_ports.py) | lists serial ports and marks the ones that look like an Arduino | "which COM port is my board?" |
| [`update_structure.py`](update_structure.py) | redraws the repository map at the bottom of the main README. `--check` only checks it. | after adding, moving or deleting files. The Git hook in [`.githooks/`](../.githooks/) runs it on every commit. |

They only need the repo's own environment (`uv sync`). `update_structure.py` needs nothing but Python itself, which is why GitHub can run it on every pull request ([`.github/workflows/checks.yml`](../.github/workflows/checks.yml)).
