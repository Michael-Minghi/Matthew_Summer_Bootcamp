# Setup (Windows), step by step

> Twelve steps, each with a check: everything Matthew needs on his laptop (task F1)

About 1–2 hours, in this order. Each step ends with a **check**. Tick task F1 in the planner when step 12 is clean.

> [!IMPORTANT]
> Keep your code in a plain folder such as `C:\Users\<you>\Code\`, **not** inside OneDrive (on many laptops `Documents` and `Desktop` are synced to OneDrive). Syncing the thousands of small files in `.venv` makes everything slow and breaks things.

### 1. GitHub: account and invitation

Make a free account at [github.com](https://github.com) if you don't have one, and send Michael your username. He'll invite you to this repository (`Michael-Minghi/Matthew_Summer_Bootcamp`). Accept the email invitation: it expires after seven days. The whole pipeline is in [github.md](github.md).
**Check:** you can see the repository on github.com while signed in.

### 2. VS Code

Download from [code.visualstudio.com/download](https://code.visualstudio.com/download) (Windows, *User Installer x64*). In the installer, keep **Add to PATH** ticked and tick the two **"Open with Code"** options.
**Check:** open VS Code and press `Ctrl+Shift+P`. The Command Palette appears.

### 3. uv: Python and libraries, managed for you

Open **PowerShell** (Start menu → type "PowerShell") and paste:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

(Or: `winget install --id=astral-sh.uv -e`.) Then close PowerShell and open a new one, so it finds `uv`.
uv installs the right Python (3.11) and the exact libraries this repo needs into a private folder, `.venv`. You never install Python yourself. [uv docs: working on projects](https://docs.astral.sh/uv/guides/projects/)
**Check:** `uv --version` prints a version number.

### 4. Git for Windows

Download from [git-scm.com/install/windows](https://git-scm.com/install/windows) (*Git for Windows/x64 Setup*). The defaults are fine, with one exception: at **"Choosing the default editor used by Git"**, pick **Use Visual Studio Code as Git's default editor**. Then tell Git who you are (use the email of your GitHub account):

```powershell
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

If VS Code was open while you installed Git, restart it so it finds Git.
**Check:** `git --version` prints a version number.

### 5. Get the repository onto your laptop

1. In VS Code: `Ctrl+Shift+P` → **Git: Clone** → **Clone from GitHub** → sign in to GitHub in the browser when asked → pick **Michael-Minghi/Matthew_Summer_Bootcamp** → choose your `Code` folder → **Open**.
2. "Do you trust the authors of the files in this folder?" → **Yes, I trust the authors**.
3. A pop-up offers this repo's **recommended extensions** → **Install All**. (Missing it? Extensions panel → type `@recommended`.) They're listed in [`.vscode/extensions.json`](../.vscode/extensions.json): Python, Ruff, Claude Code, GitHub Pull Requests, and Mermaid diagrams in the Markdown preview.

**Check:** the Explorer (`Ctrl+Shift+E`) shows the folders `capstone`, `docs`, `modules`, `planner`, `tools` and `weeks`, with `README.md` below them.

### 6. Build the environment and switch on the Git hook

Open VS Code's terminal (`` Ctrl+` ``) and run:

```powershell
uv sync
git config core.hooksPath .githooks
```

- `uv sync` downloads Python 3.11 and every library listed in [`pyproject.toml`](../pyproject.toml) into `.venv`. The first time takes a few minutes (OpenCV and MediaPipe are big). It also writes `uv.lock` if it doesn't exist yet. Run it again after every `git pull`.
- The second line switches on the repo's two [Git hooks](../.githooks/). Before every commit, one redraws everything drawn from the plan and the [repository map](../README.md#repository-map) in the README. Before every push, the other stops you pushing to `main` by mistake: your work goes through a week branch and a pull request.
- Open any `.py` file. If VS Code asks for a Python interpreter, choose the one in **`.venv`** (also: `Ctrl+Shift+P` → **Python: Select Interpreter**).

**Check:** `uv run python modules/00_Foundations/demo/hello_repo.py` prints a short tour of the repo, and `uv run python tools/planner.py today` shows week 0.

### 7. Claude Code

You need a Claude account with a paid plan (Pro, Max, Team or Enterprise) or a Claude Console account. Agree with Michael which one you'll use.

1. The **Claude Code** extension (by Anthropic) was installed in step 5. Otherwise, search for it in Extensions.
2. Open any file, click the **Spark icon** at the top right of the editor (or **✻ Claude Code** in the status bar, bottom right), click **Sign in**, and finish in the browser.
3. *Optional:* to also run `claude` in the terminal, install the command-line version in PowerShell: `irm https://claude.ai/install.ps1 | iex`.

**Check:** ask it *"What is this repository for?"*. It should answer from [`CLAUDE.md`](../CLAUDE.md). Then read [02_Claude](../modules/02_Claude/README.md) and do the [Claude Code 101](https://academy.claude.com/courses/claude-code-101) course on Claude Academy (about 1.5 hours). Docs: [Claude Code in VS Code](https://code.claude.com/docs/en/vs-code).

### 8. conda (Miniforge): install now, use later

This repo runs on **uv**. But many research tools, tutorials and labs use **conda** environments instead ("`conda install …`"), so it's worth having and recognising. Install **Miniforge**, the free community edition: [github.com/conda-forge/miniforge](https://github.com/conda-forge/miniforge) → the Windows installer → *Just Me*, defaults. Use it from the **Miniforge Prompt** in the Start menu (you don't need `conda init`).

```powershell
conda create -n try-conda python=3.11 numpy     # make an environment
conda activate try-conda
python -c "import numpy; print(numpy.__version__)"
conda deactivate
conda env remove -n try-conda                    # and throw it away
```

| | uv (this repo) | conda |
|---|---|---|
| environment lives | in the project (`.venv`) | centrally, by name (`try-conda`) |
| recipe | `pyproject.toml` + `uv.lock` | `environment.yml` |
| run something | `uv run python file.py` | `conda activate name`, then `python file.py` |

**Check:** `conda --version` in the Miniforge Prompt.

### 9. TouchDesigner

Download from [derivative.ca/download](https://derivative.ca/download) and install. On first start, sign in with a (free) Derivative account and choose a **Non-Commercial** licence. Details in [04_Interaction_TouchDesigner](../modules/04_Interaction_TouchDesigner/README.md#install-and-licence).
**Check:** in TouchDesigner, press `Tab` in the network: the operator menu opens.

### 10. Arduino IDE 2

Download from [arduino.cc/en/software](https://www.arduino.cc/en/software) and install (allow the USB drivers if asked). Plug in your board with a USB **data** cable.
**Check:** `uv run python tools/list_serial_ports.py` lists your board. No board found? See the tips in [05_Output_Arduino](../modules/05_Output_Arduino/README.md#software-and-documentation).

### 11. Rhino 8 (+ COMPAS)

Install Rhino 8 with your licence from [rhino3d.com/download](https://www.rhino3d.com/download/). COMPAS needs no setup now: the first script you run in Rhino with a `# r: compas` line installs it ([01_Python](../modules/01_Python/README.md)).
**Check:** Rhino opens; the command `ScriptEditor` opens Rhino's Python editor.

### 12. Check everything

```powershell
uv run python tools/check_setup.py
uv run python tools/check_setup.py --camera     # also tries your webcam
```

Read any `[FAIL]` lines first. Each one says how to fix it. Paste the summary line into [`weeks/week-00_setup/logbook.md`](../weeks/week-00_setup/logbook.md).

<details>
<summary><b>Troubleshooting setup</b></summary>

| Problem | Fix |
|---|---|
| `uv`, `git` or `code` *"is not recognized"* | Close **all** VS Code windows and terminals and reopen them, so they see the new PATH. Still not? Sign out of Windows and back in. |
| *"running scripts is disabled on this system"* | Use the uv command exactly as above (it includes `-ExecutionPolicy ByPass`). You never need to "activate" `.venv`: `uv run` does it for you. |
| `uv sync` fails | Check the internet connection and run it again. Still failing? Copy the error into Claude and ask what it means. |
| the webcam doesn't open | *Windows Settings → Privacy & security → Camera*: allow desktop apps. Close Teams, Zoom or anything else using the camera. |
| VS Code shows a different Python | `Ctrl+Shift+P` → **Python: Select Interpreter** → `.venv`. |
| everything is slow, or strange file errors | Is the repo inside OneDrive? Move it to `C:\Users\<you>\Code\`. |

</details>

## Then

Open [`weeks/week-00_setup/`](../weeks/week-00_setup/) and finish the week: your first branch, commit and pull request is next.
