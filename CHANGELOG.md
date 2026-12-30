# Changelog

Every release is listed here, newest first. Version numbers follow semantic versioning.

## 0.2.0 - 2026-12-30

Rules for content, for any product. Each names its source and what that source is worth.

- New page `references/content.md`: a one-page content strategy on the desk before the first post, a
  look at the best in the field before building, the first second, the check of the finished file
  before the owner sees it, original work only, labels for what AI made, and a judgement after 20
  posts or more.
- The limits: the owner types every password and code. Only the owner closes a browser that holds
  their sign-ins.
- The check-in: a post's numbers are read the next day and written down with the hour.
- The desk: the notes of one run are folded into the sections at the start of the next.

A desk made with an earlier version needs no change. `content-strategy.md` is written when the next
post is asked for.

## 0.1.1 - 2026-12-28

Two faults found on the first real use, a few hours after 0.1.0.

- The test case `first-day-small-kitchen` now ships its `CLAUDE.md`, the project's rule that only
  the owner writes to customers. The repo's ignore list had kept every file of that name out.
- `desk.py claims -` reads piped text as UTF-8. On a Windows console a currency sign was read
  wrongly, and "₹1,999" was reported as "999".

## 0.1.0 - 2026-12-28

First version. An early release: read "Known limits" in the README.

- The first day: the product in brief from the project's own files, a check for whether a
  stranger can buy today, at most five questions, and a first plan.
- The daily check-in: contacts recorded, tomorrow's work prepared, drafts checked against the
  claims page, the count in one line.
- The weekly page, the month against its target, and a judgement of the manager's own work.
- The limits: what it does alone, what it asks first, what it never does, and a table where the
  owner allows one kind of action with a limit.
- The desk: eight files in the project. The folder with people's names ignores itself in git.
- `scripts/desk.py`: `where`, `init`, `tally`, `claims`, with 15 tests.
- Three test cases with invented products, in the layout `claude plugin eval` reads.
