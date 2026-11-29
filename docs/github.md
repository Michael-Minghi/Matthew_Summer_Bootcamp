# GitHub: publish, share, and the weekly loop

> How Michael publishes the repository, how Matthew gets access, and how every week travels through GitHub

![Three lanes, Michael, GitHub and Matthew: Michael publishes the repository (A) and invites Matthew (B, the focal handoff, valid for seven days); Matthew accepts (C), clones and sets up (D), and every week pushes a branch and opens a pull request (E), which GitHub checks; Michael reviews and merges (F)](figures/github_flow.svg)

| Step | Who | What | How long |
|---|---|---|---|
| [A](#a-michael-publish-the-repository) | Michael | publish the repository: private, on your account | 15 min, once |
| [A2](#a2-michael-settings-and-a-dry-run) | Michael | settings, then test the whole loop yourself | 15 min, once |
| [B](#b-michael-invite-matthew) | Michael | invite Matthew as a collaborator | 2 min, once |
| [C, D](#c-d-matthew-accept-clone-set-up) | Matthew | accept within 7 days, clone, set up | 1–2 hours, once |
| [E, F](#e-f-every-week) | both | a branch and a pull request every week; review and merge | every week |

## Before you start: two decisions

**1. Private or public?** Make it **private**. It holds Matthew's name, university and work in progress, and only the two of you need it. (If you ever make it public, take Matthew's details out of `CLAUDE.md` first.)

**2. How to protect `main`.** The weekly loop only works if Matthew's work reaches `main` through pull requests. GitHub can enforce that with branch protection, but on the free plan only in public repositories; a private repository needs GitHub Pro (or a paid team plan). So:

- **If your account has GitHub Pro** (check your account's billing settings), protect `main` in step A2.
- **Either way,** this repository protects `main` on Matthew's laptop: its `pre-push` hook ([`.githooks/pre-push`](../.githooks/pre-push)) refuses to push to `main` and explains how to move the work onto a week branch. It's switched on in setup step 6.

## A. Michael: publish the repository

You need Git, uv and the GitHub CLI, logged in as `Michael-Minghi` (you did this for `SLT_PhD`; `gh auth status` confirms it).

```bash
# 1. Unzip, then check what you've got
cd Matthew_Summer_Bootcamp
git status                              # "nothing to commit, working tree clean"*
git log --oneline                       # the history so far
uv sync                                 # makes .venv, and uv.lock: the exact library versions
uv run pytest                           # the repo-health tests all pass
uv run python tools/planner.py check    # the plan is valid and everything drawn from it is current

# 2. Commit the lock file, so you and Matthew get identical libraries (the hook adds it to the README map)
git add uv.lock
git commit -m "Lock the library versions"

# 3. Create the private repository on GitHub and push main, in one command
gh repo create Matthew_Summer_Bootcamp --private --source=. --remote=origin --push \
  --description "Matthew's summer bootcamp: camera, TouchDesigner, Arduino, Python and Rhino"
```

\* If `git status` lists `.githooks/pre-commit` and `.githooks/pre-push` as changed, the unzip dropped their "executable" flag and Git would skip them: `chmod +x .githooks/*` puts it back. (Unzipping with `unzip Matthew_Summer_Bootcamp.zip` in the Terminal keeps it.)

**Check:** `gh repo view --web` opens it. The README shows the system map and the plan's figures, and the *Actions* tab shows a green **checks** run on `main`.

<details>
<summary>Without the GitHub CLI</summary>

- **VS Code:** open the folder, then *Source Control* → **Publish Branch** → *Publish to GitHub private repository*.
- **Or by hand:** create an **empty** repository named `Matthew_Summer_Bootcamp` on github.com (no README, no `.gitignore`, no licence), then:

  ```bash
  git remote add origin https://github.com/Michael-Minghi/Matthew_Summer_Bootcamp.git
  git push -u origin main
  ```

</details>

> [!NOTE]
> **Your copy may push to `main`; Matthew's won't.** The repository's hooks are on in the folder you unzipped (`core.hooksPath` is `.githooks`), and so is a one-line exception for you: `git config bootcamp.allowMainPush true`. A fresh clone, like Matthew's, doesn't have it. Use it for maintenance, such as re-planning in `planner/plan.json`.

## A2. Michael: settings and a dry run

**Settings → General → Pull Requests:** keep *Allow merge commits* (it keeps Matthew's individual commits, the record of his process), and tick **Automatically delete head branches**, so merged week branches tidy themselves away.

**Branch protection** (GitHub Pro, or a public repository): Settings → *Branches* → **Add classic branch protection rule**, with the branch name pattern `main`, then:

- [x] **Require a pull request before merging** → **Require approvals**: 1
- [x] **Require status checks to pass before merging** → search for and add **repo-health**
- [ ] *Do not allow bypassing the above settings*: leave it off, so you can still maintain `main` yourself

Then **Create**.

**Dry run (10 minutes, worth it).** Test the whole loop as if you were Matthew, before he depends on it:

```bash
git switch -c pipeline-test
uv run python tools/planner.py done F1      # tick a task: plan.json, week 0's table and the figures change
git commit -am "Test the pipeline"           # the hook checks they match the plan being committed
git -c bootcamp.allowMainPush=false push origin pipeline-test:main   # push to main as Matthew would: refused, with the fix
git push -u origin pipeline-test             # the week-branch way, which Matthew will use
gh pr create --fill                          # the pull request
gh pr checks --watch                         # GitHub runs the checks: wait for "pass"
gh pr close --delete-branch                  # tidy up: closes it and deletes the branch, here and on GitHub
git switch main                              # if you aren't back on main already
```

The pipeline works if the push to `main` was refused with instructions, the checks pass, and the pull request shows the ticked task and the redrawn figures.

## B. Michael: invite Matthew

You need Matthew's GitHub username. Then, on the repository's page: **Settings → Collaborators** (in the *Access* section) → **Add people** → type his username → **Add … to Matthew_Summer_Bootcamp**. Or from the terminal:

```bash
gh api --method PUT repos/Michael-Minghi/Matthew_Summer_Bootcamp/collaborators/MATTHEWS-USERNAME
```

- He gets an email, and the invitation **expires after seven days**. Tell him it's coming.
- With GitHub Free you can add unlimited collaborators on private repositories.
- As a collaborator he can push branches, open, review and merge pull requests. Only you can invite people, change the visibility or delete the repository, and merge into a protected branch without approvals.

If the invitation expires, the *Collaborators* page shows it as pending: remove it and invite him again.

## C, D. Matthew: accept, clone, set up

1. **Accept the invitation** from the email, within seven days.
2. **Follow [the setup guide](setup.md)**, steps 1 to 12. Step 5 clones the repository in VS Code (*Clone from GitHub* lists it once you're signed in), and step 6 switches on the two Git hooks:

   ```powershell
   git config core.hooksPath .githooks
   ```

3. **Check it:** `uv run python tools/check_setup.py`. Its *Git and GitHub* section shows the remote, your branch and whether the hooks are on.
4. **Start week 0:** open [`weeks/week-00_setup/`](../weeks/week-00_setup/). Your first pull request is part of it.

## E, F. Every week

![The weekly loop: Monday review, sessions that each end in a commit, the Friday pull request, the checks on GitHub, Michael's review and the merge, then the next Monday](figures/weekly_loop.svg)

| When | Who | What |
|---|---|---|
| Monday | Matthew | `git switch main` → `git pull` → `uv sync` → `git switch -c week-05` → `/today` |
| each session | Matthew | work; commit what works; tick the task in the planner; a line in the logbook |
| Friday | Matthew | logbook reflection → `/review` → push → **open a pull request** (the template asks a few questions) |
| automatically | GitHub | the **checks**: the repository map and the plan's tables and figures are current, every Python file parses |
| the weekend | Michael | *Files changed*: comment on lines → **Review changes** → *Approve* or *Request changes* → **Merge pull request** (*Create a merge commit*) |
| after the merge | Matthew | `git switch main` → `git pull` |

**What Michael reviews:** the ticked tasks in `planner/plan.json` (one line each), the week's `logbook.md`, the code in the exercises, and the redrawn figures in the README.

**A routine for your own planner.** To keep the review in your week, add a routine to `routines.json` in `planner-data`, for example:

```json
{"id": "matthew-pr", "title": "Review Matthew's pull request", "short": "Matthew", "minutes": 45, "slot": "am", "days": ["sat"], "from": "2026-12-05", "note": "github.com/Michael-Minghi/Matthew_Summer_Bootcamp/pulls"}
```

## When something goes wrong

| What you see | Why | What to do |
|---|---|---|
| `pre-push: main is protected` | you committed on `main` instead of a week branch | `git switch -c week-05` (your commits come along) → `git push -u origin week-05` → `git branch -f main origin/main`. Then open the pull request. |
| the pull request says *This branch has conflicts* | `main` changed since you branched | `git switch week-05` → `git merge main` → resolve the conflict in VS Code ([Foundations exercise 5](../modules/00_Foundations/exercises/ex05_merge_conflict.md)) → commit → push |
| a red ✗ on the pull request | a check failed | click **Details**. Usually the map or the plan's figures are stale: `uv run python tools/planner.py update`, `uv run python tools/update_structure.py`, commit, push. Then switch the hooks on, so it doesn't happen again. |
| `Permission denied` or `403` when pushing | the invitation isn't accepted yet, or VS Code is signed in to another GitHub account | accept the invitation; check *Accounts* (bottom left in VS Code) |
| the invitation expired | seven days passed | Michael removes the pending invitation and invites again |
| a conflict in `uv.lock` | both sides added libraries | take `main`'s version, then run `uv lock` and commit |
| a conflict in a week page's task table, `planner/README.md` or a figure | both sides changed the plan (you ticked a task, Michael re-planned) | if `planner/plan.json` itself conflicts, resolve it first and keep both changes. Then `uv run python tools/planner.py update` redraws everything generated from the merged plan, which clears those conflicts. Commit. |
| `GitHub blocks files larger than 100 MiB` | a video or model in a commit (Git already warns above 50 MiB) | take it out of the commit, keep it outside the repo, and add its folder to `.gitignore` |
| you forgot to branch on Monday, nothing pushed yet | same as the first row | the same three commands: your commits move to the week branch |

## Check the pipeline any time

```powershell
uv run python tools/check_setup.py      # tools, libraries, Git and GitHub, hooks, Arduino
uv run python tools/planner.py check    # the plan and everything drawn from it
uv run pytest                           # the repository's own tests
```
