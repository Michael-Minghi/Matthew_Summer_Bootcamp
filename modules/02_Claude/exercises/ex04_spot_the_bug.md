# Exercise 4: Spot the bug

**Goal:** experience first-hand that confident-looking code can be wrong, and that tests and your own reading catch it.
**Time:** 45 minutes.

[`spot_the_bug.py`](spot_the_bug.py) contains three small helpers "written by an AI" for an installation: LED brightness from a distance sensor, an average of motion readings, and a seconds-to-frames converter. Each has **one** bug that would show up on opening night.

1. Run the tests:

   ```powershell
   uv run pytest modules/02_Claude/exercises/tests/test_spot_the_bug.py
   ```

   Read the failures slowly. What did each test expect, and what came out?
2. **Without Claude** (15 minutes): find and fix each bug. Tip: try the functions by hand in a Python shell (`uv run python`, then `from spot_the_bug import *` after `import sys; sys.path.append("modules/02_Claude/exercises")`).
3. Now ask Claude:
   > *Review @modules/02_Claude/exercises/spot_the_bug.py for bugs. Don't fix anything. Just list what you see and why it matters for a live installation.*
   Compare with what you found. Did it find the same three? Did it flag something that isn't a bug? Did you find something it missed?
4. Make all tests pass. Commit with a message naming the three bugs.

**Logbook:** which bug would have been worst in a real installation, and why? How would you have noticed it without tests?

**Done when:** `uv run pytest modules/02_Claude` passes and your reflection is written.
