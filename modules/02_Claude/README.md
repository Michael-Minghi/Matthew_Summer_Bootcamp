# 02 · Claude: working with an AI pair-programmer

> Using Claude Code in VS Code as a tutor and pair-programmer, without letting it think for you

**Why this matters for your thesis.** Over the next months you'll want to try many ideas quickly: a new sensor, a TouchDesigner trick, a Grasshopper script. An AI assistant that can read your whole project, explain code, run tests and suggest fixes makes you much faster. But only if *you* stay the designer. The jury will ask you how your installation works. Use Claude to learn, not to skip learning.

## What Claude Code is

Claude Code is Anthropic's coding assistant. In VS Code it sits in a side panel next to your files (look for the **spark** icon). Unlike a chat website, it can **read the files in this repository, run commands in the terminal, run your tests, and edit files**, always asking your permission first, and showing you exactly what it wants to change.

**This repository is set up to brief it.** At the start of every session Claude Code automatically reads [`CLAUDE.md`](../../CLAUDE.md) in the repo root. That file tells it who you are, what the bootcamp is for, and to act as a *tutor*: hints before answers, you run the commands, explain the why. Open `CLAUDE.md` and read it. It's about you.

## Getting started

Setup is in the main [README](../../README.md) (step 7). In short: install the **Claude Code** extension by Anthropic, click the spark icon, and sign in with a Claude account. Claude Code needs a paid plan (Pro or Max) or a Claude Console (API) account.

| How to… | Do this |
|---|---|
| open Claude | the spark icon at the top right of an open file, or **✻ Claude Code** in the status bar |
| point it at code | select lines, then press `Alt+K` to insert a reference to them (like `@ex02_stairs.py#5-10`); or type `@` and a file name |
| see the commands and skills | type `/` in the prompt box |
| plan before doing | type `/plan` followed by your task, or switch the mode at the bottom of the prompt box. Claude writes a plan for you to approve before it touches anything. |
| undo Claude's edits | hover over an earlier message → rewind (*checkpoints*) |
| check what it knows about the repo | `/context` lists the memory files it loaded (you should see `CLAUDE.md`) |
| start fresh | `/clear` (a long, wandering conversation makes it less focused) |

## This repo's own commands (skills)

These live in [`.claude/skills/`](../../.claude/skills/). Each is a Markdown file of instructions. Open one and see how it works.

| Type | It will… |
|---|---|
| `/today` | read today's plan (`tools/planner.py today`), your branch, commits and this week's logbook, and propose a plan for today's session |
| `/hint ex03_room_acoustics` | give you a graded hint for an exercise. Ask again for a bigger one. It won't hand you the answer. |
| `/check 01_Python` | run the tests and explain the results in plain words |
| `/done V2` | check that a task is really finished (its tests pass, or what it asks for exists), then tick it in the plan |
| `/review` | pre-review your branch before you open a pull request |
| `/logbook 5` | ask you three questions and draft your week-5 logbook entry in your words |

## How to ask well

A good request has **context, goal, constraints and a "done when"**. Compare:

> ❌ "fix my code"
>
> ✅ "In `modules/03_Input_OpenCV/exercises/ex02_colour_tracking.py`, `largest_blob_centre` returns None even when the mask clearly has a white square. Don't fix it. Explain what my code does step by step so I can find the problem."

More patterns are in [`template/prompt_templates.md`](template/prompt_templates.md).

## Golden rules

1. **Try first, then ask.** Ten minutes of being stuck is where learning happens. Then ask for a *hint*.
2. **Never accept code you can't explain.** Ask "explain this line by line" until you can.
3. **Commit before big changes.** Then any experiment, yours or Claude's, can be undone with Git.
4. **Read the diff.** Claude shows its proposed edits. You approve them, so you're responsible for them.
5. **Verify.** Run the tests, run the script, look at the output. AI can sound confident and be wrong ([exercise 4](exercises/ex04_spot_the_bug.md) proves it).
6. **Physical things need your eyes.** Claude can't see your TouchDesigner network or your breadboard. Describe what you see, or paste a screenshot.
7. **Never paste passwords or API keys** into a prompt.

## Learn more (official sources)

- [Claude Code overview](https://code.claude.com/docs/en/overview) · [VS Code extension](https://code.claude.com/docs/en/vs-code) · [Quickstart](https://code.claude.com/docs/en/quickstart)
- [How CLAUDE.md works (memory)](https://code.claude.com/docs/en/memory) · [Skills and slash commands](https://code.claude.com/docs/en/skills)
- [Best practices](https://code.claude.com/docs/en/best-practices) · [Common workflows](https://code.claude.com/docs/en/common-workflows)
- [Claude Code 101](https://academy.claude.com/courses/claude-code-101): a short course on Claude Academy (12 lessons, about 1.5 hours)
- [Prompt engineering guide](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview)

## In this folder

| Folder | What's inside |
|---|---|
| [`demo/`](demo/) | [`README.md`](demo/README.md): how this repo configures Claude (CLAUDE.md + skills), explained · [`example_session.md`](demo/example_session.md): an annotated example of a good session |
| [`template/`](template/) | [`prompt_templates.md`](template/prompt_templates.md) · [`SKILL_TEMPLATE.md`](template/SKILL_TEMPLATE.md) (write your own `/command`) · [`CLAUDE_TEMPLATE.md`](template/CLAUDE_TEMPLATE.md) (for your thesis repo) |
| [`exercises/`](exercises/) | five exercises: repo tour, the hint ladder, plan mode, spot the bug, write your own skill |
