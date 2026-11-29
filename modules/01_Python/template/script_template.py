"""One sentence: what this script does.

A few lines on WHY it exists and how to run it:

    uv run python path/to/this_script.py --help

Copy this file when you start a new script. Keep the shape:
docstring -> imports -> settings -> functions -> main() -> the `if __name__` line.
"""

# 1. Imports: standard library first, then other people's libraries, then ours.
from __future__ import annotations

import argparse
from pathlib import Path

# import numpy as np
# from bootcamp.mapping import map_range

# 2. Settings: values you might want to change, in CAPITALS, in one place.
HERE = Path(__file__).resolve().parent
DEFAULT_SIZE = 10


# 3. Functions: small, named after what they do, each with a docstring.
def make_something(size: int) -> list:
    """Return a list of `size` numbers (replace with your own logic)."""
    return list(range(size))


# 4. main(): reads the command line, calls the functions, prints/saves results.
def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--size", type=int, default=DEFAULT_SIZE, help="how many items")
    args = parser.parse_args()

    result = make_something(args.size)
    print(f"Made {len(result)} things: {result}")


# 5. Only run main() when this file is run directly - not when another file imports it.
if __name__ == "__main__":
    main()
