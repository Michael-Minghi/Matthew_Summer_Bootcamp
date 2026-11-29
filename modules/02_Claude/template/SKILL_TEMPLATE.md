---
name: my-skill-name
description: One sentence - what this skill does and when to use it. Claude reads this to decide when the skill fits.
argument-hint: "[what to type after the command]"
disable-model-invocation: true
---

<!--
HOW TO USE THIS TEMPLATE
1. Make a folder:  .claude/skills/my-skill-name/   (lower-case, dashes)
2. Copy this file into it and rename it to SKILL.md
3. Change `name` to the folder name, write the description, delete this comment.
4. In Claude Code, type /my-skill-name and something after it.

Front matter fields used above:
  name                      -> the command you type: /my-skill-name
  description               -> what it does; also lets Claude choose it by itself
  argument-hint             -> the grey hint shown when you type the command
  disable-model-invocation  -> true = only runs when YOU type it (good for anything that writes files)

$ARGUMENTS below is replaced by whatever you type after the command.
-->

Do <the task> for: $ARGUMENTS

1. First, gather what you need: <which files to read, which commands to run>.
2. Then <the main steps, in order>.
3. Reply in this format: <e.g. three bullet points, a table, a draft file>.

Rules: <what it must never do, e.g. "don't change any files", "ask before writing">.
