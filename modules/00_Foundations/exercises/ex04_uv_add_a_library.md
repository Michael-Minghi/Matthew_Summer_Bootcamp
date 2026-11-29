# Exercise 4: Add a library with uv

**Goal:** see exactly what happens when a project gains a new library, so `pyproject.toml` and `uv.lock` stop being mysterious.
**Time:** 30 minutes.

[`rich`](https://pypi.org/project/rich/) is a library for beautiful terminal output (colours, tables, progress bars).

1. On a new branch, run:

   ```powershell
   uv add rich
   ```

2. Open **Source Control**. Two files changed. Click each one and read the diff:
   - `pyproject.toml`: one new line in `dependencies`. That's *what we asked for*.
   - `uv.lock`: many new lines. That's *exactly what got installed* (versions, and the libraries `rich` itself needs).
3. Create `modules/00_Foundations/exercises/rich_modules.py` that prints a table of the bootcamp modules. Start here, and look up `Table` in the [rich docs](https://rich.readthedocs.io/):

   ```python
   from rich.console import Console
   from rich.table import Table

   table = Table(title="Matthew's Summer Bootcamp")
   table.add_column("Module")
   table.add_column("Week")
   table.add_row("00_Foundations", "1")
   # TODO: add the other modules
   Console().print(table)
   ```

4. Run it: `uv run python modules/00_Foundations/exercises/rich_modules.py`
5. Decide: keep `rich`, or `uv remove rich`? Write your reason in the commit message.

**Think about it:** why do we commit `uv.lock`, but never `.venv/`?

**Done when:** your table prints, and your PR shows the `pyproject.toml`/`uv.lock` change (or its removal) with a good commit message.
