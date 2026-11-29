"""Draw the docs' figures into docs/figures/: the system, the weekly loop and the GitHub pipeline.

    uv run python tools/draw_figures.py           # redraw all three
    uv run python tools/draw_figures.py --check   # exit 1 if a figure is out of step with this script

Their layout is editorial, so it's set by hand here rather than computed: edit this script,
never the SVGs. The style is the one in tools/skin.py (docs/figures/README.md explains it).
The plan's own figures (timeline, tracks) are drawn by tools/planner.py instead.
Standard library only.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Callable, Dict

import skin as sk

ROOT = Path(__file__).resolve().parent.parent
OUT = Path("docs/figures")
W = 800


def zone(x, y, w, h, label) -> str:
    """A group box with its name as a small label on its top edge."""
    return "\n".join([sk.rect(x, y, w, h, sk.ink(0.02), sk.ink(0.10), 0.8, 8),
                      sk.rect(x + 12, y - 6, sk.grid4(sk.text_w(label, 8, True, 0.18) + 12), 12, sk.PAPER),
                      sk.eyebrow(x + 18, y + 3, label, sk.SOFT, 8)])


def system_map() -> str:
    b = sk.heading(32, 40, "How the pieces fit", "Matthew's Summer Bootcamp · the system")
    b.append(zone(24, 104, 752, 248, "The live system"))
    b.append(zone(24, 384, 752, 120, "Design computation"))
    # live system, top row
    b.append(sk.node(48, 132, 112, 64, "Webcam", "or a sensor", "input"))
    b.append(sk.node(208, 132, 152, 64, "Vision", "OpenCV · MediaPipe", "plain", "03"))
    b.append(sk.node(408, 132, 168, 64, "TouchDesigner", "the brain", "focal", "04"))
    b.append(sk.node(624, 132, 128, 64, "Projector", "screen · sound", "quiet"))
    # live system, bottom row
    b.append(sk.node(208, 256, 152, 64, "Sensors", "knob · distance", "input"))
    b.append(sk.node(408, 256, 168, 64, "Arduino", "the hands", "plain", "05"))
    b.append(sk.node(624, 256, 128, 64, "LEDs · servos", "light · motion", "quiet"))
    b.append(sk.connector([(160, 164), (208, 164)]))
    b.append(sk.connector([(360, 164), (408, 164)]))
    b.append(sk.arrow_label(384, 148, "OSC"))
    b.append(sk.connector([(576, 164), (624, 164)]))
    b.append(sk.connector([(472, 196), (472, 256)]))
    b.append(sk.arrow_label(440, 226, "serial"))
    b.append(sk.connector([(512, 256), (512, 196)]))
    b.append(sk.arrow_label(548, 226, "sensors"))
    b.append(sk.connector([(360, 288), (408, 288)]))
    b.append(sk.connector([(576, 288), (624, 288)]))
    # design computation
    b.append(sk.node(48, 412, 168, 64, "Python + COMPAS", "logic · geometry", "plain", "01"))
    b.append(sk.node(264, 412, 152, 64, "Grasshopper", "parameters", "plain"))
    b.append(sk.node(464, 412, 128, 64, "Rhino 8", "the model", "quiet"))
    b.append(sk.node(624, 412, 128, 64, "Claude Code", "beside every step", "optional", "02"))
    b.append(sk.connector([(216, 444), (264, 444)]))
    b.append(sk.connector([(416, 444), (464, 444)]))
    strip, end = sk.legend(536, 32, W - 32, [
        (("box",) + sk.TREATMENT["focal"][:2], "The brain: where you decide what happens"),
        (("box",) + sk.TREATMENT["plain"][:2], "Code you write"),
        (("box",) + sk.TREATMENT["input"][:2], "Where data comes from"),
        (("box",) + sk.TREATMENT["quiet"][:2], "What people see and feel"),
        (("box", sk.ink(0.02), sk.ink(0.20), "4,3"), "Your tutor"),
        (("line", sk.MUTED), "Data")],
        ["The numbers in the tags are the modules that teach each part."])
    return sk.svg_document(
        "system-map", "How the pieces fit",
        "A webcam feeds the vision code (module 03), which sends OSC to TouchDesigner (module 04), the focal "
        "brain. TouchDesigner drives a projector and, over serial, an Arduino (module 05), which drives LEDs and "
        "servos and sends sensor values back. Below, the design computation chain: Python and COMPAS (module 01), "
        "Grasshopper, Rhino 8. Claude Code (module 02) sits beside every step.",
        W, end + 8, "\n".join(b + [strip]))


def weekly_loop() -> str:
    b = sk.heading(32, 40, "A week, in six steps", "Matthew's Summer Bootcamp · the rhythm")
    b.append(sk.node(48, 104, 184, 64, "Monday review", "pull · branch · /today", "plain", "1"))
    b.append(sk.node(308, 104, 184, 64, "Sessions", "commit · tick · log", "plain", "2"))
    b.append(sk.node(568, 104, 184, 64, "Pull request", "Friday · logbook · /review", "focal", "3"))
    b.append(sk.node(568, 232, 184, 64, "Checks", "map · plan · Python", "store", "4"))
    b.append(sk.node(308, 232, 184, 64, "Michael reviews", "comments · approve", "quiet", "5"))
    b.append(sk.node(48, 232, 184, 64, "Merge", "into main", "quiet", "6"))
    b.append(sk.connector([(232, 136), (308, 136)]))
    b.append(sk.arrow_label(270, 120, "×5"))
    b.append(sk.connector([(492, 136), (568, 136)]))
    b.append(sk.connector([(660, 168), (660, 232)]))
    b.append(sk.arrow_label(696, 200, "push"))
    b.append(sk.connector([(568, 264), (492, 264)]))
    b.append(sk.connector([(308, 264), (232, 264)]))
    b.append(sk.connector([(140, 232), (140, 168)]))
    b.append(sk.arrow_label(176, 200, "pull"))
    strip, end = sk.legend(336, 32, W - 32, [
        (("box",) + sk.TREATMENT["focal"][:2], "The pull request: the week's heartbeat"),
        (("box",) + sk.TREATMENT["plain"][:2], "Matthew"),
        (("box",) + sk.TREATMENT["store"][:2], "GitHub, automatically"),
        (("box",) + sk.TREATMENT["quiet"][:2], "Michael")],
        ["Every session ends with a commit; every week ends with a pull request."])
    return sk.svg_document(
        "weekly-loop", "A week, in six steps",
        "A loop of six steps: 1 Monday review (pull, branch, /today); 2 sessions, about five, each ending in a "
        "commit, a tick and a logbook line; 3 the Friday pull request, the focal step; 4 the checks on GitHub; "
        "5 Michael's review; 6 the merge into main, after which the next Monday begins with a pull.",
        W, end + 8, "\n".join(b + [strip]))


def github_flow() -> str:
    b = sk.heading(32, 40, "From your laptop to Matthew's", "Matthew's Summer Bootcamp · the GitHub pipeline")
    lanes = [("Michael", 24), ("GitHub", 280), ("Matthew", 536)]
    for i, (name, x) in enumerate(lanes):
        b.append(sk.rect(x, 96, 240, 432, sk.ink(0.025) if i % 2 == 0 else sk.ink(0.045), sk.ink(0.10), 0.8, 8))
        b.append(sk.eyebrow(x + 120, 116, name, sk.MUTED, 8, "middle"))
    b.append(sk.node(48, 136, 192, 64, "Publish", "gh repo create --push", "plain", "A"))
    b.append(sk.node(304, 136, 192, 64, "Private repository", "main · checks", "store"))
    b.append(sk.node(48, 240, 192, 64, "Invite Matthew", "Settings › Collaborators", "focal", "B"))
    b.append(sk.node(304, 240, 192, 64, "Invitation", "valid for 7 days", "store"))
    b.append(sk.node(560, 240, 192, 64, "Accept", "email · github.com", "plain", "C"))
    b.append(sk.node(560, 344, 192, 64, "Clone · set up", "uv sync · hooks on", "plain", "D"))
    b.append(sk.node(560, 448, 192, 64, "Week branch", "Friday pull request", "plain", "E"))
    b.append(sk.node(304, 448, 192, 64, "Checks", "map · plan · Python", "store"))
    b.append(sk.node(48, 448, 192, 64, "Review · merge", "every weekend", "quiet", "F"))
    b.append(sk.connector([(240, 168), (304, 168)]))
    b.append(sk.connector([(240, 272), (304, 272)], sk.ACCENT, 1.2, marker="arrow-accent"))
    b.append(sk.connector([(496, 272), (560, 272)], sk.ACCENT, 1.2, marker="arrow-accent"))
    b.append(sk.connector([(656, 304), (656, 344)]))
    b.append(sk.connector([(656, 408), (656, 448)]))
    b.append(sk.connector([(560, 480), (496, 480)]))
    b.append(sk.connector([(304, 480), (240, 480)]))
    strip, end = sk.legend(560, 32, W - 32, [
        (("box",) + sk.TREATMENT["focal"][:2], "The handoff: accept within 7 days"),
        (("box",) + sk.TREATMENT["plain"][:2], "A step someone takes"),
        (("box",) + sk.TREATMENT["store"][:2], "On GitHub"),
        (("box",) + sk.TREATMENT["quiet"][:2], "Review")],
        ["The letters match the steps in docs/github.md."])
    return sk.svg_document(
        "github-flow", "From your laptop to Matthew's",
        "Three lanes: Michael, GitHub, Matthew. A: Michael publishes the repository with gh repo create, making a "
        "private repository on GitHub. B: he invites Matthew, the focal handoff; GitHub holds the invitation for "
        "seven days. C: Matthew accepts. D: he clones and sets up. E: every week he pushes a branch and opens a "
        "pull request, which GitHub checks. F: Michael reviews and merges.",
        W, end + 8, "\n".join(b + [strip]))


FIGURES: Dict[str, Callable[[], str]] = {
    "system_map.svg": system_map,
    "weekly_loop.svg": weekly_loop,
    "github_flow.svg": github_flow,
}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="only check that the figures are current")
    args = parser.parse_args(argv)
    stale = []
    for name, draw in FIGURES.items():
        target = ROOT / OUT / name
        svg = draw()
        current = target.read_text(encoding="utf-8").replace("\r\n", "\n") if target.exists() else None
        if current == svg:
            continue
        if args.check:
            stale.append(name)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            crlf = target.exists() and b"\r\n" in target.read_bytes()  # keep a Windows checkout's line endings
            target.write_text(svg, encoding="utf-8", newline="\r\n" if crlf else "\n")
            print("drew", (OUT / name).as_posix())
    if stale:
        print("Out of step with tools/draw_figures.py: {}. Run `uv run python tools/draw_figures.py`.".format(
            ", ".join(stale)))
        return 1
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):  # UTF-8 with \n line endings, even through a Windows pipe
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    sys.exit(main())
