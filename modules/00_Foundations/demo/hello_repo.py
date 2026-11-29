"""Demo: a script that explores this repository.

    uv run python modules/00_Foundations/demo/hello_repo.py

It shows four everyday things a Python script does:
  1. find out where it is            (pathlib)
  2. read a settings file            (tomllib reads pyproject.toml)
  3. look at files and folders       (Path.iterdir, Path.glob)
  4. ask another program something   (subprocess runs git)
Read it top to bottom, then try the challenges at the end.
"""

from __future__ import annotations

import subprocess
import sys
import tomllib
from pathlib import Path

# 1. Where am I? __file__ is this script; .parents[3] goes up three folders
#    (demo -> 00_Foundations -> modules) to the repo root.
ROOT = Path(__file__).resolve().parents[3]


def project_info() -> dict:
    """2. Read pyproject.toml - the same file uv reads."""
    with open(ROOT / "pyproject.toml", "rb") as f:
        return tomllib.load(f)["project"]


def modules() -> list:
    """3. The numbered module folders in modules/, with the one-line summary from each README."""
    found = []
    for folder in sorted((ROOT / "modules").iterdir()):
        if folder.is_dir() and folder.name[:2].isdigit():
            summary = ""
            readme = folder / "README.md"
            if readme.exists():
                for line in readme.read_text(encoding="utf-8").splitlines():
                    if line.startswith("> "):
                        summary = line[2:]
                        break
            exercises = len(list((folder / "exercises").glob("ex*")))
            found.append((folder.name, summary, exercises))
    return found


def git(*args: str) -> str:
    """4. Run a git command and return what it prints."""
    try:
        result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "(git not available)"


def main() -> None:
    info = project_info()
    print(f"Project: {info['name']} {info['version']}")
    print(f"Python here: {sys.version.split()[0]}  (pyproject asks for {info['requires-python']})")
    print(f"Libraries: {', '.join(d.split('>')[0].split('=')[0] for d in info['dependencies'])}\n")

    print("Modules:")
    for name, summary, exercises in modules():
        print(f"  {name:<30} {exercises} exercises   {summary}")

    weeks = sorted(p.name for p in (ROOT / "weeks").glob("week-*") if p.is_dir())
    print(f"\nWeeks: {len(weeks)}, from {weeks[0]} to {weeks[-1]}  (open weeks/ to start)")

    print(f"\nGit branch: {git('branch', '--show-current')}")
    print("Last commits:")
    for line in git("log", "--oneline", "-5").splitlines():
        print("  " + line)


if __name__ == "__main__":
    main()

# Challenges:
#   a) Also print how many .py files each module has (hint: folder.rglob("*.py")).
#   b) Print the total number of exercise tests (files named test_*.py).
#   c) Ask Claude to explain the git() function - then explain it back in your own words.
