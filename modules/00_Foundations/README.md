# 00 · Foundations: VS Code, the terminal, Git & GitHub, uv

> How to work: VS Code, the terminal, Git and GitHub, and uv environments

**Why this matters for your thesis.** All your work over the next months will live in repositories like this one. A repository is a project folder with a perfect memory: you can always see what changed, when and why, go back to last Tuesday's version, and try a risky idea without breaking what works. It is also how Michael (and later your tutors, collaborators or a fabricator) can see your work and comment on it. Jury members notice this kind of rigour.

Everything here works the same way in professional studios and research labs, ETH Zurich included.

## The ideas, in architecture terms

| Word | What it is | Think of it as… |
|---|---|---|
| **repository** (repo) | a project folder that remembers its whole history | the project's drawing register |
| **commit** | a saved snapshot of the whole project, with a message | issuing a revision: "Rev C - widened the stair" |
| **branch** | a parallel line of work | developing a design option without touching the approved scheme |
| **main** | the main branch: the approved state | the current issued set |
| **pull request** (PR) | "please merge my branch", with a discussion and review | a design crit before the option is adopted |
| **merge** | bringing a branch's commits into main | the option becomes the scheme |
| **GitHub** | the website that hosts the shared copy | the project server everyone syncs with |
| **clone / pull / push** | copy the repo down / get others' changes / send yours up | download the set / get the latest revisions / upload yours |
| **virtual environment** (`.venv`) | this project's private Python and libraries | the project's own materials library, separate from every other project |
| **uv** | the tool that builds and runs `.venv` | the site manager who orders exactly the materials on the spec |

## A 10-minute VS Code tour

Open this repository in VS Code and find each of these. Hover over the icons on the far left (the *Activity Bar*):

| Where | Shortcut (Windows) | What for |
|---|---|---|
| **Explorer** | `Ctrl+Shift+E` | the files and folders |
| **Search** | `Ctrl+Shift+F` | find text in every file |
| **Source Control** | `Ctrl+Shift+G` | Git: see changes, commit, push, branches |
| **Testing** (beaker icon) | | run the exercise tests with a click |
| **Extensions** | `Ctrl+Shift+X` | add-ons (this repo recommends a few) |
| **Claude Code** (spark icon) | | your AI pair-programmer (see `02_Claude`) |
| **Command Palette** | `Ctrl+Shift+P` | *everything* VS Code can do, searchable. When lost, start here. |
| **Quick Open** | `Ctrl+P` | jump to any file by typing part of its name |
| **Terminal** | `` Ctrl+` `` | a command line inside VS Code (PowerShell on Windows) |
| **Markdown preview** | `Ctrl+Shift+V` | read a README the way GitHub shows it, diagrams included |

The **status bar** along the bottom shows your current Git branch (bottom left) and the Python environment (bottom right, once a `.py` file is open). Both are clickable.

## The terminal in ten commands

You type a command and press Enter; the computer answers. On Windows the VS Code terminal runs PowerShell.

| Command | What it does |
|---|---|
| `pwd` | where am I? (print working directory) |
| `ls` | list the files here |
| `cd modules/01_Python` | go into a folder (`Tab` completes the name for you) |
| `cd ..` | go up one folder |
| `code .` | open the current folder in VS Code |
| `uv run python modules/01_Python/demo/run_demo.py` | run a Python script inside the project's environment |
| `uv run pytest modules/01_Python` | run the tests for a module |
| `git status` | what has changed since my last commit? |
| `↑` (arrow up) | repeat an earlier command |
| `Ctrl+C` | stop the program that is running |

## Git: the weekly loop you'll use

You work on a **branch for each week**, and finish the week with a **pull request** that Michael reviews.

```mermaid
gitGraph
  commit id: "main: end of week 4"
  branch week-05
  checkout week-05
  commit id: "V1 camera works"
  commit id: "V2 colour mask"
  commit id: "logbook week 5"
  checkout main
  merge week-05 id: "PR reviewed + merged"
  commit id: "Michael updates the plan"
```

| Step | In VS Code (click) | In the terminal (type) |
|---|---|---|
| 1. Start the week from the latest main | branch name in the status bar → `main`, then **Sync Changes** | `git switch main` then `git pull` |
| 2. Make the week's branch | Command Palette → **Git: Create Branch...** → `week-05` | `git switch -c week-05` |
| 3. Save a step: commit | Source Control → **+** next to the files (stage) → type a message → **Commit** | `git add -A` then `git commit -m "Add colour mask to ex02"` |
| 4. Send it to GitHub: push | **Publish Branch** (first time), then **Sync Changes** | `git push -u origin week-05` (first time), then `git push` |
| 5. Ask for a review | on github.com: the yellow **Compare & pull request** button; fill in the template | |
| 6. After Michael merges | switch to `main` and sync, then delete the old branch | `git switch main` then `git pull` |

**Commit small and often.** A good message says what changed, in a few words: `Add colour mask to ex02`, `Fix servo jitter with easing`. Messages like `stuff`, `update` or `asdf` won't help you find anything later.

**Three rules.** Never commit directly to `main` (always use a branch). Never commit passwords or keys. Never commit huge files (videos, big renders); link to them instead.

## uv: your Python toolbox

`pyproject.toml` lists what the project needs. `uv.lock` pins the exact versions, and uv writes it for you. `.venv/` is the environment that uv builds from those two files.

| Command | What it does | When |
|---|---|---|
| `uv sync` | make `.venv` match `pyproject.toml` + `uv.lock` | after cloning, and after every `git pull` |
| `uv run <command>` | run something inside `.venv` (no "activating" needed) | every time you run Python here |
| `uv add <library>` | add a library (edits `pyproject.toml` and `uv.lock`) | when you need something new; then commit both files |
| `uv remove <library>` | take one out again | |
| `uv tree` | show which library needs which | when curious |

### And conda?

**conda** (installed with Miniforge) is the other environment manager you'll meet in research code. Many older COMPAS tutorials and ETH course repositories start with `conda create ...` or include an `environment.yml`. Both tools do the same job: they give one project its own isolated Python. **Never mix them in one project.** This repo uses uv only. When a repo has an `environment.yml`, that's a conda project: open the **Miniforge Prompt** and run `conda env create -f environment.yml`.

## Markdown in two minutes

Every README is written in Markdown: plain text with a few symbols. Open this file and press `Ctrl+Shift+V` to see both versions side by side.

```markdown
# Big heading      ## Smaller heading
**bold**  *italic*  `code`
- a list item
1. a numbered item
[a link](https://example.com)     ![an image](media/photo.jpg)
| a | table |
|---|---|
| 1 | 2 |
```

GitHub also draws diagrams from text written in **Mermaid** (like the Git diagram above). See the links below.

## Learn more (official sources)

- VS Code: [docs](https://code.visualstudio.com/docs) · [Python in VS Code tutorial](https://code.visualstudio.com/docs/python/python-tutorial) · [Source control in VS Code](https://code.visualstudio.com/docs/sourcecontrol/overview) · [Source control quickstart](https://code.visualstudio.com/docs/sourcecontrol/quickstart)
- Git: [download for Windows](https://git-scm.com/install/windows) · [short beginner videos](https://git-scm.com/learn) · [*Pro Git*, free book](https://git-scm.com/book/en/v2)
- GitHub: [GitHub Skills: interactive courses](https://skills.github.com), start with [Introduction to GitHub](https://github.com/skills/introduction-to-github) · [GitHub Docs](https://docs.github.com) · [Diagrams in Markdown (Mermaid)](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
- uv: [docs](https://docs.astral.sh/uv/) · [working on projects](https://docs.astral.sh/uv/guides/projects/)
- conda: [Miniforge](https://github.com/conda-forge/miniforge) (the installer we use) · [conda-forge](https://conda-forge.org/download)
- Mermaid: [docs](https://mermaid.js.org)

## In this folder

| Folder | What's inside |
|---|---|
| [`demo/`](demo/) | [`first_pull_request.md`](demo/first_pull_request.md): your first branch, commit and PR, step by step · [`hello_repo.py`](demo/hello_repo.py): a script that explores this repo |
| [`template/`](template/) | [`PROJECT_README_TEMPLATE.md`](template/PROJECT_README_TEMPLATE.md): copy it into every new experiment folder |
| [`exercises/`](exercises/) | five short exercises: commit, branch + PR, Markdown, adding a library, a merge conflict |
