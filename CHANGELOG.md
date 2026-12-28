# Changelog

Every release is listed here, newest first. Version numbers follow semantic versioning.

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
