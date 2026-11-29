# Demo: how this repository briefs Claude

Claude Code starts every session with no memory of previous ones. Everything it "knows" about this project comes from files in the repository. Here is what it reads, and when.

```mermaid
flowchart TD
  start["You open the Claude panel<br/>in this repo"] --> claude_md["CLAUDE.md is loaded automatically:<br/>who you are, the rules, the conventions"]
  claude_md --> ask["You type a request"]
  ask --> read["Claude reads files as it needs them:<br/>module READMEs, exercises, tests"]
  ask --> skill["Or you type /hint, /today ...<br/>its SKILL.md is loaded and followed"]
  read --> act["It proposes actions:<br/>run tests, show a diff, explain"]
  skill --> act
  act --> you["You approve, reject or redirect"]
```

## 1. `CLAUDE.md`: the briefing

[`CLAUDE.md`](../../../CLAUDE.md) sits in the repo root. Claude Code loads it at the start of **every** session. It contains:

- **who** it's helping (you), and your level;
- **how** to help: the tutor rules (hint ladder, you run the commands, explain the why);
- **where** things are: the repository map;
- **conventions**: uv only, OSC ports, the serial protocol, Python 3.9 for Rhino code;
- **workflow**: branches per week, PRs, updating the README map.

Rules of thumb from the official docs: keep it short (under about 200 lines), concrete ("run `uv run pytest`" rather than "test your code") and free of contradictions. Check that it loaded by typing `/context`.

Personal preferences that shouldn't go to GitHub can go in a `CLAUDE.local.md` next to it. That file is already in `.gitignore`. For example: "I'm tired today, keep explanations very short."

## 2. Skills: reusable instructions you trigger with `/`

Each folder in [`.claude/skills/`](../../../.claude/skills/) holds a `SKILL.md`: a little Markdown "recipe" with a header (front matter) and instructions. For example `hint`:

```markdown
---
name: hint
description: Give Matthew a graded hint for a bootcamp exercise without giving away the solution. ...
argument-hint: "[exercise, e.g. ex03_room_acoustics]"
---

Matthew is stuck on a bootcamp exercise: $ARGUMENTS
...
```

- `name` becomes the command: `/hint`.
- `$ARGUMENTS` is replaced with whatever you type after the command (`/hint ex02_stairs`).
- `description` also lets Claude use the skill by itself when it fits. Ask "I'm stuck on the stairs exercise" and it may follow the hint rules without you typing `/hint`.
- `disable-model-invocation: true` (used by `/review` and `/logbook`) means "only when Matthew types it".

## 3. Module READMEs: the details, on demand

Claude doesn't load every README at the start. It reads the one for the folder you're working in when it needs to. That's why each module's README explains its own conventions.

## Try it

1. Open the Claude panel and type: *"What do you know about me and this project? Where did that information come from?"* It should mention `CLAUDE.md`.
2. Type `/today`.
3. Open `.claude/skills/today/SKILL.md` and compare what it did with what the file says.
