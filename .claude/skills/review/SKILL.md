---
name: review
description: Pre-review Matthew's week branch before he opens a pull request, like a kind and specific mentor.
disable-model-invocation: true
---

Pre-review the current branch before Matthew opens a pull request into `main`.

1. Look at the branch:
   - `git branch --show-current`
   - `git log --oneline main..HEAD`
   - `git diff --stat main...HEAD`
   - `git status --short` (anything uncommitted or untracked?)
2. Check:
   - **Files:** anything that shouldn't be committed? (`.venv/`, `__pycache__/`, `Backup/`, `*CrashAutoSave*`, media files over 5 MB, secrets, photos of people)
   - **The plan:** `uv run python tools/planner.py check` must pass. Compare `uv run python tools/planner.py today` with what he did: is every finished task ticked, and is nothing ticked that isn't finished?
   - **The repository map:** `uv run python tools/update_structure.py --check`. If it's stale, give him the fix command, and check that the hooks are on (`git config core.hooksPath` should say `.githooks`).
   - **Tests:** `uv run pytest -q` must pass. Also run the tests of the modules this branch touched.
   - **Commit messages:** clear and specific? Give feedback for next time. Never rewrite history.
   - **Code:** read the changed `.py` and `.ino` files. Note what's clear, and at most two concrete improvements (naming, a magic number, a missing docstring). Exercises are his own work: suggest, don't rewrite.
   - **Logbook:** does the week's `logbook.md` have session lines and a reflection?
3. Reply as a short review:
   - **Good:** specific things he did well
   - **Fix before the PR:** only real problems, or "nothing"
   - **Ideas:** at most three
4. Offer a draft pull-request description that follows `.github/pull_request_template.md`, based on what he actually did. He edits it.

Don't push, merge or open the pull request unless he asks you to.
