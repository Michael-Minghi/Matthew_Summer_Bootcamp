# Exercise 3: Markdown

**Goal:** write a page that looks good on GitHub. You'll write READMEs, logbook entries and project pages all through the thesis.
**Time:** 30 minutes.

Create `modules/00_Foundations/exercises/my_markdown_playground.md` and put these things in it. Check the preview as you go (`Ctrl+Shift+V`).

1. A heading, a short paragraph with one **bold** and one *italic* word.
2. A bulleted list of three projects that inspire you, each one a [link](https://example.com).
3. A table comparing two of them: columns *Input*, *Brain*, *Output*.
4. An image: save a screenshot into `modules/00_Foundations/exercises/media/` and show it with `![description](media/your-image.png)`.
5. A Mermaid flowchart of one of those projects. Start from this and change it:

   ````markdown
   ```mermaid
   flowchart LR
     visitor["Visitor walks in"] --> sensor["Camera"] --> brain["Software decides"] --> light["Lights respond"]
   ```
   ````

6. Commit, push, and open the file on github.com. Does the diagram render there?

**Done when:** all six parts render correctly on GitHub.

Reference: [GitHub's guide to diagrams in Markdown](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) · [Mermaid docs](https://mermaid.js.org).
