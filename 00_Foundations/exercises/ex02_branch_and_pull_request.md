# Exercise 2: Branch and pull request

**Goal:** go round the full review loop once: branch → commits → pull request → review → merge.
**Time:** 30 minutes, plus waiting for Michael.

1. Finish the [demo](../demo/first_pull_request.md) from step 6: open a pull request for your `week-00-setup` branch.
2. Fill in the PR template honestly: what you did, what you learned, what you're unsure about.
3. Before you press *Create*, look at the **Files changed** tab. Is everything there on purpose? (No stray files, nothing from `.venv/`?)
4. When Michael comments, reply to each comment. Make the requested change on the same branch, commit, push, and watch the PR update.
5. After the merge: `git switch main`, `git pull`, and delete your branch.

**Bonus:** in Claude Code, run `/review` on your branch *before* opening the PR and compare its feedback with Michael's.

**Done when:** your first PR is merged and your local `main` contains it (`git log --oneline -3`).
