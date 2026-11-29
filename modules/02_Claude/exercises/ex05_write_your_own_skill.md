# Exercise 5: Write your own skill

**Goal:** customise your assistant for the way *you* work, and set up the thesis repo you'll use next.
**Time:** 1 hour. **When:** week 10 (task C6).

## Part A: a `/crit` command

Architecture students live by the crit. Make Claude run one on your work.

1. Copy [`../template/SKILL_TEMPLATE.md`](../template/SKILL_TEMPLATE.md) to `.claude/skills/crit/SKILL.md`.
2. Fill it in so that `/crit <file or folder>`:
   - reads the README, logbook entry or project page you point it at;
   - responds like a jury panel of three, each in one short paragraph (e.g. a tutor who cares about concept, an engineer who cares about how it works, a visitor who cares about the experience);
   - ends with the **one question** the jury would most likely ask you;
   - never rewrites your text.
3. Try it: `/crit capstone`. Then improve the instructions until the answers are useful. Commit each version, so the history shows how you tuned it.

## Part B: your thesis repo's `CLAUDE.md`

1. Create a new repository for your thesis (with Michael's help if you like).
2. Copy [`../template/CLAUDE_TEMPLATE.md`](../template/CLAUDE_TEMPLATE.md) to its root as `CLAUDE.md` and fill it in for your thesis.
3. Decide: should Claude be a *tutor* (as here) or more of a *collaborator* now? Write that decision into the file.

**Done when:** `/crit` works and is committed, and your thesis repo has a `CLAUDE.md`.

Reference: [Skills and slash commands](https://code.claude.com/docs/en/skills) · [How CLAUDE.md works](https://code.claude.com/docs/en/memory)
