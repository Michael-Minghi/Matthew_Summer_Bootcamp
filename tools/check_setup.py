"""Check that everything for the bootcamp is installed and working.

    uv run python tools/check_setup.py            # the normal check
    uv run python tools/check_setup.py --camera   # also try to open your webcam

Read the lines marked [FAIL] first - each one says how to fix it.
[WARN] lines are worth a look but won't stop you.
"""

from __future__ import annotations

import argparse
import glob
import importlib
import os
import subprocess
import sys
from pathlib import Path
from typing import List, Optional

ROOT = Path(__file__).resolve().parent.parent

results: List[str] = []


def report(status: str, message: str, hint: str = "") -> None:
    tag = {"ok": "[ OK ]", "warn": "[WARN]", "fail": "[FAIL]", "info": "[info]"}[status]
    print(f"{tag} {message}")
    if hint:
        print(f"       -> {hint}")
    results.append(status)


def run(command: List[str]) -> Optional[str]:
    """Run a command in the repo folder and return its first line of output, or None if it fails."""
    try:
        out = subprocess.run(command, capture_output=True, text=True, timeout=20, cwd=ROOT)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if out.returncode != 0:
        return None
    text = (out.stdout or out.stderr).strip()
    return text.splitlines()[0] if text else ""


def check_python() -> None:
    version = ".".join(str(n) for n in sys.version_info[:3])
    in_venv = Path(sys.prefix).resolve() == (ROOT / ".venv").resolve()
    if sys.version_info[:2] == (3, 11) and in_venv:
        report("ok", f"Python {version}, running inside the project's .venv")
    elif not in_venv:
        report("warn", f"Python {version}, but NOT inside the project's .venv",
               "run this with `uv run python tools/check_setup.py` from the repo folder")
    else:
        report("warn", f"Python {version} (the bootcamp expects 3.11)", "run `uv sync` to rebuild .venv")


def check_libraries() -> None:
    libraries = [
        ("numpy", "numpy"), ("cv2", "OpenCV"), ("mediapipe", "MediaPipe"),
        ("pythonosc", "python-osc"), ("serial", "pyserial"), ("matplotlib", "matplotlib"),
        ("compas", "COMPAS"), ("bootcamp", "bootcamp (our own library in src/)"), ("pytest", "pytest"),
    ]
    for module, label in libraries:
        try:
            imported = importlib.import_module(module)
        except Exception as error:  # ImportError, or a broken install
            report("fail", f"{label} cannot be imported ({type(error).__name__})",
                   "run `uv sync` in the repo folder, then try again")
            continue
        version = getattr(imported, "__version__", "")
        report("ok", f"{label} {version}".rstrip())


def check_tools() -> None:
    git = run(["git", "--version"])
    if git:
        report("ok", git)
        name = run(["git", "config", "user.name"])
        email = run(["git", "config", "user.email"])
        if name and email:
            report("ok", f"Git knows who you are: {name} <{email}>")
        else:
            report("warn", "Git doesn't know your name/email yet",
                   'git config --global user.name "Your Name"  and  '
                   'git config --global user.email "you@example.com"')
    else:
        report("fail", "Git is not installed (or not on PATH)",
               "install Git for Windows from https://git-scm.com/install/windows")

    uv = run(["uv", "--version"])
    if uv:
        report("ok", uv)
    else:
        report("warn", "uv not found on PATH", "see docs/setup.md, step 3 (install uv)")

    claude = run(["claude", "--version"])
    if claude:
        report("ok", f"Claude Code CLI {claude}")
    else:
        report("info", "Claude Code CLI not found - fine if you only use the VS Code extension")


def check_git_and_github() -> None:
    """Is this folder connected to GitHub, on the right branch, with the hooks on?"""
    if not run(["git", "--version"]) or run(["git", "rev-parse", "--is-inside-work-tree"]) != "true":
        report("warn", "This folder isn't a Git repository",
               "clone it from GitHub as in docs/setup.md, step 5")
        return
    remote = run(["git", "remote", "get-url", "origin"])
    if remote and "github.com" in remote:
        report("ok", f"Connected to GitHub: {remote}")
    elif remote:
        report("info", f"The remote 'origin' is {remote}")
    else:
        report("warn", "No GitHub remote yet ('origin')",
               "Matthew: clone the repository (docs/setup.md, step 5). Michael: docs/github.md, step A")
    hooks = run(["git", "config", "--get", "core.hooksPath"])
    if hooks == ".githooks":
        report("ok", "Git hooks on: generated parts redraw on every commit; pushes to main are stopped")
    else:
        report("warn", "The repo's Git hooks aren't switched on yet",
               "run once in the repo folder:  git config core.hooksPath .githooks")
    if run(["git", "ls-files", "uv.lock"]):
        report("ok", "uv.lock is in Git: everyone gets the same library versions")
    else:
        report("info", "uv.lock isn't committed yet",
               "commit it (git add uv.lock): it records the exact library versions")
    branch = run(["git", "branch", "--show-current"])
    if branch in ("main", "master"):
        report("info", f"You're on {branch}: start a week branch before you change things",
               "git switch -c week-NN   (e.g. week-05)")
    elif branch:
        report("ok", f"On branch {branch}")


def check_apps() -> None:
    if not sys.platform.startswith("win"):
        report("info", "Skipping the app check (it only knows Windows install folders)")
        return
    program_files = os.environ.get("ProgramFiles", r"C:\Program Files")
    local_app_data = os.environ.get("LOCALAPPDATA", "")
    apps = {
        "TouchDesigner": [os.path.join(program_files, "Derivative", "TouchDesigner*", "bin", "TouchDesigner.exe")],
        "Arduino IDE": [os.path.join(local_app_data, "Programs", "Arduino IDE", "Arduino IDE.exe"),
                        os.path.join(program_files, "Arduino IDE", "Arduino IDE.exe")],
        "Rhino 8": [os.path.join(program_files, "Rhino 8", "System", "Rhino.exe")],
    }
    for app, patterns in apps.items():
        found = [match for pattern in patterns for match in glob.glob(pattern)]
        if found:
            report("ok", f"{app} found")
        else:
            report("info", f"{app} not found in the usual folder (fine if you installed it elsewhere)")


def check_serial_ports() -> None:
    try:
        from bootcamp.serial_link import list_ports
        ports = list_ports()
    except Exception as error:
        report("warn", f"Could not list serial ports ({type(error).__name__})")
        return
    likely = [p for p in ports if p.likely_arduino]
    if likely:
        report("ok", "Arduino-like board connected on " + ", ".join(p.device for p in likely))
    elif ports:
        report("info", "Serial ports found, none look like an Arduino: " + ", ".join(p.device for p in ports))
    else:
        report("info", "No serial ports - plug in your Arduino when you get to modules/05_Output_Arduino")


def check_camera(index: int) -> None:
    try:
        from bootcamp.camera import open_camera
        cap = open_camera(index)
        ok, frame = cap.read()
        cap.release()
    except Exception as error:
        report("fail", f"Camera {index} did not open: {error}")
        return
    if ok and frame is not None:
        height, width = frame.shape[:2]
        report("ok", f"Camera {index} works ({width} x {height})")
    else:
        report("fail", f"Camera {index} opened but returned no picture",
               "close other apps that use the camera and try again")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--camera", action="store_true", help="also test the webcam")
    parser.add_argument("--camera-index", type=int, default=0)
    args = parser.parse_args()

    print("Bootcamp setup check\n====================")
    check_python()
    check_libraries()
    check_tools()
    check_git_and_github()
    check_apps()
    check_serial_ports()
    if args.camera:
        check_camera(args.camera_index)

    fails, warns = results.count("fail"), results.count("warn")
    print(f"\nSummary: {results.count('ok')} OK, {warns} warnings, {fails} problems.")
    if fails == 0:
        print("You're ready. Next: weeks/week-00_setup/README.md, then your first pull request.")
    return 1 if fails else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):  # UTF-8 with \n line endings, even through a Windows pipe
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    sys.exit(main())
