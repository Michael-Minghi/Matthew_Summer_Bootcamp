# Prompt templates

Copy, fill in the `<...>`, send. Use `@` to point at files, or select code and press `Alt+K`.

## Understand

```text
Explain @<file> to me as if I'm an architecture student who knows basic Python.
Go section by section. After each section, ask me one question to check I followed.
```

```text
What does this line do, and why is it written this way rather than <my idea>? <select the line, Alt+K>
```

```text
I keep reading the word "<term>" in <context>. Explain it with an everyday or architectural analogy, then show the smallest code example.
```

## Get unstuck without being handed the answer

```text
/hint <exercise name>
```

```text
My code in @<file> does <what happens> but I expected <what I wanted>.
Don't fix it. Ask me questions that help me find the problem myself.
```

```text
Here's the error: <paste it>. What does it mean in plain words, and where should I look first?
```

## Plan before building

```text
/plan I want to <goal>. Constraints: <e.g. only Python + TouchDesigner, must run at 30 fps, by Friday>.
Give me a short plan with steps I can do myself, and say which step is the riskiest.
```

## Review and improve

```text
Review @<file> like a friendly tutor: 2 things that are good, 2 concrete improvements. Don't rewrite it.
```

```text
/review
```

## Learn a new tool or library

```text
I want to use <library/operator>. Point me to the official docs page for it, then show the smallest working example
that fits this repo's conventions (CLAUDE.md). Tell me what each line does.
```

## Hardware (Claude can't see it, so describe it)

```text
My Arduino sketch @<file> uploads fine but <symptom>. My wiring: <pin → part, list each wire>.
What are the three most likely causes, in order? Give me one check for each.
```

## Writing

```text
Help me turn these notes into my logbook entry: <notes>. Keep it in my voice, first person, short. Don't add anything I didn't say.
```
