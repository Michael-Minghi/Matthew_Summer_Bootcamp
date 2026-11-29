# Exercise 5: A merge conflict, on purpose

**Goal:** meet a merge conflict in a safe place, so a real one never scares you.
**Time:** 30 minutes.

A *conflict* happens when two branches change **the same lines** of a file differently. Git can't guess which one you want, so it asks you. It's like two people redlining the same detail differently: someone has to decide.

Do this after exercise 3 is merged, so `my_markdown_playground.md` exists on `main`. (Any file on `main` works, e.g. your logbook entry.)

1. From `main`, create a branch `option-a`. In `modules/00_Foundations/exercises/my_markdown_playground.md` change the first heading to `# Option A`. Commit.
2. Switch back to `main` (`git switch main`). Create another branch `option-b`. Change the *same* heading to `# Option B`. Commit.
3. Now merge one into the other:

   ```powershell
   git merge option-a
   ```

   Git reports `CONFLICT (content)`. Don't panic.
4. Open the file in VS Code. You'll see the two versions marked with `<<<<<<<`, `=======` and `>>>>>>>`, and buttons above them: *Accept Current*, *Accept Incoming*, *Accept Both*. Click **Resolve in Merge Editor** for a side-by-side view.
5. Choose (or write a combination, e.g. `# Option A + B`), save, then:

   ```powershell
   git add modules/00_Foundations/exercises/my_markdown_playground.md
   git commit
   ```

6. Clean up: `git switch main`, `git branch -D option-a option-b`.

If anything goes wrong mid-merge: `git merge --abort` puts everything back the way it was.

**Done when:** you've resolved the conflict yourself and can explain in your logbook what *current* and *incoming* meant.
