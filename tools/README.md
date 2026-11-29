# tools

> Helper scripts: the planner, the setup check, OSC and serial helpers, and what draws the figures

Run them from the repo folder with `uv run python tools/<name>.py`. Each one explains itself with `--help`.

| Tool | What it does | Typical use |
|---|---|---|
| [`planner.py`](planner.py) | **the planner.** With no arguments it opens the planner page in your browser ([`planner_page.html`](planner_page.html)); `today`, `done V2`, `start`, `reopen`, `drop`; `update` redraws everything drawn from `planner/plan.json`; `check` validates it | every session |
| [`check_setup.py`](check_setup.py) | checks Python, the libraries, Git, GitHub and the hooks, uv, the apps, the Arduino and (with `--camera`) the webcam. Every problem comes with a fix. | the first day, and whenever something seems broken |
| [`osc_monitor.py`](osc_monitor.py) | prints the OSC messages arriving on a port (default 7000): a stethoscope for your network | "is my script really sending?" `--port 7001` shows what TouchDesigner sends back |
| [`osc_test_sender.py`](osc_test_sender.py) | sends smooth fake presence and hand data, like the camera demos would | build the TouchDesigner side without standing in front of a camera |
| [`list_serial_ports.py`](list_serial_ports.py) | lists serial ports and marks the ones that look like an Arduino | "which COM port is my board?" |
| [`draw_figures.py`](draw_figures.py) | draws the docs' three figures (the system map, the weekly loop, the GitHub pipeline); `--check` only checks them | after changing a figure's layout in the script |
| [`skin.py`](skin.py) | the drawing kit both figure scripts share: SVG primitives in the style described in [`docs/figures`](../docs/figures/README.md) | when drawing a new figure |
| [`update_structure.py`](update_structure.py) | redraws the repository map at the bottom of the main README; `--check` only checks it | rarely by hand: the Git hook runs it on every commit |

All of them need only the repo's own environment (`uv sync`), and `planner.py`, `draw_figures.py` and `update_structure.py` need nothing but Python itself. That's why the [Git hooks](../.githooks/) can run them on every commit, and GitHub on every pull request ([`.github/workflows/checks.yml`](../.github/workflows/checks.yml)).
