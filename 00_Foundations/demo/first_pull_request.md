# Demo: your first branch, commit and pull request

This is the whole Git loop once, slowly. It takes about 20 minutes. After that, every week works the same way.

**Before you start:** you've done the setup in the main [README](../../README.md), the repo is open in VS Code, and `uv run python tools/check_setup.py` shows no `[FAIL]` lines.

## 1. Look before you touch

Open the terminal (`` Ctrl+` ``) and run:

```powershell
git status
git log --oneline -5
```

`git status` should say `On branch main`. `git log` shows the last five commits: that is the project's history, newest first.

If `git status` lists **`uv.lock`** as an untracked file, that's fine: `uv sync` wrote it during setup. It records the exact version of every library, so everyone gets the same ones. You'll include it in your first commit below.

## 2. Make a branch

Bottom-left of VS Code, click the branch name `main` → **Create new branch...** → type `week-00-setup` → Enter.
(Terminal version: `git switch -c week-00-setup`.)

The status bar now says `week-00-setup`. Anything you commit goes on this branch, and `main` stays untouched.

## 3. Change something

1. Open `logbook/week-00.md`.
2. Fill in the first two sections (what you installed, what surprised you).
3. Save (`Ctrl+S`).

Open **Source Control** (`Ctrl+Shift+G`). Your file shows with an **M** (modified). Click it to see a *diff*: red lines were removed, green lines were added.

## 4. Commit

1. Hover over the file and click **+** (*stage*: "this change goes in the next commit"). Stage `uv.lock` too, if it's listed.
2. Type a message in the box at the top: `Add week 0 logbook entry`
3. Click **Commit**.

(Terminal version: `git add logbook/week-00.md uv.lock` then `git commit -m "Add week 0 logbook entry"`.)

If you added `uv.lock`, look at the commit afterwards (**Source Control → Graph**, or `git show --stat`): `README.md` is in it too. The repo's Git hook noticed a new file and redrew the repository map at the bottom of the README, all by itself. That's what setup step 6 switched on.

## 5. Push

Click **Publish Branch**. VS Code may ask you to sign in to GitHub in your browser the first time. Allow it.
(Terminal version: `git push -u origin week-00-setup`.)

## 6. Open the pull request

1. Go to the repository on github.com. A yellow bar says **week-00-setup had recent pushes → Compare & pull request**. Click it.
2. The description box is pre-filled from our template (`.github/pull_request_template.md`). Answer the questions briefly.
3. Click **Create pull request**.

Michael gets a notification. When he comments, you'll see it on the PR page (and by email).

## 7. Respond to the review, then merge

If Michael asks for a change, make it on the same branch, commit and push again. The PR updates by itself. When he approves, click **Merge pull request** (or he will).

## 8. Back to main

```powershell
git switch main
git pull
git branch -d week-00-setup
```

Your logbook entry is now in `main`. That's the whole loop: **branch → change → commit → push → pull request → review → merge → pull**.

> [!TIP]
> In Claude Code, `/review` gives you a friendly pre-review of your branch before you open the PR. It doesn't replace Michael's review; it catches small things first.
