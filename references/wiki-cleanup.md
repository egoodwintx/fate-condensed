# Vault Cleanup

Audit first, then fix after approval. Work in small, reviewable passes.

## 0. Baseline
1. In the profile's `vault`, run `git status --short` if it is a git repo. Note any existing edits. These are the user's in-progress work: do not revert, stage, or overwrite them.
2. Do not touch `.obsidian/` or `.git/`.

## 1. Audit (read-only)
Run `python3 ~/.claude/skills/fate-condensed/scripts/wiki_check.py --campaign <name>`. It checks:
* **Formatting:** bullets use `*`, italics use `*`, one H1, headings followed by a blank line, no trailing spaces, no triple newlines, one final newline.
* **Frontmatter or tag line:** the profile's `style` decides which applies.
* **Wikilinks:** every `[[target]]` resolves to a note.

Then check by hand, using the profile:
* **Placement:** a note's `type` should match its folder.
* **File names:** Title Case, no stray characters, no duplicates that differ only in case or spacing.
* **Index notes:** every note in a folder appears exactly once in its index (`index_notes`). Flag missing and dangling entries.
* **Template leftovers:** search for `{{`, empty placeholders, and unfilled template headings.
* **Duplicates and conflicts:** the same character or place in two notes. Report both. Do not merge without the user's decision.

Present findings grouped by category with counts and file paths. Ask which categories to fix, unless the user said "fix everything."

## 2. Fix (after approval)
1. Frontmatter and template fixes: add missing keys using the template's values. Keep existing content.
2. Index updates: add missing entries in the index's existing style. Remove dangling entries only when the target is confirmed gone.
3. Renames: use `git mv` when the vault is a repo. Update every link and index entry that pointed at the old name, then search for the old name and confirm zero hits.
4. Dead links: fix the target if the note moved. Otherwise list it in the report. Do not create stubs unless asked.
5. Deletions: never delete a note. List redundant notes and let the user decide.
6. Formatting: convert `-` bullets to `*`, and fix the other issues the validator reports. Keep prose, stats, aspects, and canon unchanged.

## 3. Verify
Re-run `wiki_check.py`, confirm the counts dropped, and check `git status` (if a repo) shows renames rather than deletions.

## 4. Report
* What was fixed, by category, with counts.
* What was left alone and why.
* The next recommended step.
* Note that the changes are uncommitted, and show how to review them (`git diff`, `git status`).
