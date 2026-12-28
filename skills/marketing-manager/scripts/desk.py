#!/usr/bin/env python3
"""The marketing manager's desk: find it, create it, count the contacts, check a draft's numbers.

Run it from the product's folder:

    python desk.py where
    python desk.py init [--at FOLDER]
    python desk.py tally [--since YYYY-MM-DD] [--by channel]
    python desk.py claims DRAFT        (DRAFT is a file, or - for text piped in)

`claims` checks numbers only, against the first table of claims.md ("We may say"). Dates with an
English month name, dates like 2027-03-15 and times like 12:15 are not taken for claims.

Standard library only. Python 3.9 or later.
"""

from __future__ import annotations

import argparse
import csv
import re
import shutil
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

DESK_MARK = "# Marketing desk"
DEFAULT_FOLDER = "marketing"
ASSETS = Path(__file__).resolve().parent.parent / "assets"
TEMPLATES = ("desk.md", "context.md", "claims.md", "learnings.md", "corrections.md", "log.md")
CONTACT_COLUMNS = ("date", "name", "group", "channel", "shown", "answer", "reason", "words", "paid", "next")
NOT_SEARCHED = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}
FEW = 5  # fewer cases than this are a hint, not a finding

_NUMBER = re.compile(r"(?<![\w.])([₹$€£]\s?)?(\d[\d,]*(?:\.\d+)?)(\s?%)?")
_NOT_SHOWN = {"", "no", "n", "0", "false"}
_MONTH = r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?"
_NOT_CLAIMS = re.compile(
    r"\b\d{4}-\d{2}-\d{2}\b"  # 2027-03-15
    r"|\b\d{1,2}:\d{2}\b"  # 12:15
    rf"|\b\d{{1,2}}(?:st|nd|rd|th)?(?:\s+(?:to|and|or)\s+\d{{1,2}}(?:st|nd|rd|th)?)?\s+{_MONTH}(?:\s+\d{{4}})?"  # 8 to 12 March 2027
    rf"|\b{_MONTH}\s+\d{{1,2}}(?:st|nd|rd|th)?\b(?:,?\s+\d{{4}})?",  # March 15, 2027
    re.IGNORECASE,
)


def is_desk(folder: Path) -> bool:
    page = folder / "desk.md"
    if not page.is_file():
        return False
    for line in page.read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            return line.strip().startswith(DESK_MARK)
    return False


def _folders(parent: Path) -> list[Path]:
    try:
        children = sorted(p for p in parent.iterdir() if p.is_dir())
    except OSError:
        return []
    return [p for p in children if p.name not in NOT_SEARCHED and not p.name.startswith(".")]


def find_desk(start: Path) -> Path | None:
    """The desk of the project at `start`: `marketing/`, or `<folder>/marketing/` up to two levels down."""
    candidates = [start / DEFAULT_FOLDER]
    for child in _folders(start):
        candidates.append(child / DEFAULT_FOLDER)
        candidates.extend(grandchild / DEFAULT_FOLDER for grandchild in _folders(child))
    return next((folder for folder in candidates if is_desk(folder)), None)


def create_desk(desk: Path) -> list[str]:
    """Create what is missing. A file that exists is never overwritten."""
    made: list[str] = []
    private = desk / "private"
    for folder in (desk, desk / "weekly", desk / "drafts", private, private / "drafts"):
        folder.mkdir(parents=True, exist_ok=True)
    for name in TEMPLATES:
        target = desk / name
        if not target.exists():
            shutil.copyfile(ASSETS / name, target)
            made.append(name)
    ignore = private / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n", encoding="utf-8")
        made.append("private/.gitignore")
    contacts = private / "contacts.csv"
    if not contacts.exists():
        with contacts.open("w", encoding="utf-8", newline="") as handle:
            csv.writer(handle).writerow(CONTACT_COLUMNS)
        made.append("private/contacts.csv")
    return made


def money(text: str) -> float:
    digits = re.sub(r"[^\d.]", "", text or "")
    try:
        return float(digits) if digits else 0.0
    except ValueError:
        return 0.0


@dataclass
class Group:
    contacts: int = 0
    shown: int = 0
    paid: int = 0
    no: int = 0
    later: int = 0
    open: int = 0
    money: float = 0.0


@dataclass
class Tally:
    groups: dict[str, Group] = field(default_factory=dict)
    reasons: dict[str, Counter] = field(default_factory=dict)  # reason -> how often in each group

    @property
    def total(self) -> Group:
        total = Group()
        for group in self.groups.values():
            for name in ("contacts", "shown", "paid", "no", "later", "open", "money"):
                setattr(total, name, getattr(total, name) + getattr(group, name))
        return total


def read_contacts(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return [{key.strip().lower(): (value or "").strip() for key, value in row.items() if key} for row in csv.DictReader(handle)]


def tally(rows: list[dict[str, str]], since: str | None = None, by: str = "group") -> Tally:
    result = Tally()
    for row in rows:
        if not any(row.values()):
            continue
        if since and row.get("date", "") < since:
            continue
        group_name = row.get(by) or f"(no {by})"
        group = result.groups.setdefault(group_name, Group())
        answer = row.get("answer", "").lower()
        paid = money(row.get("paid", ""))
        group.contacts += 1
        group.shown += row.get("shown", "").lower() not in _NOT_SHOWN
        group.money += paid
        if paid > 0:
            group.paid += 1
        elif answer == "no":
            group.no += 1
        elif answer == "later":
            group.later += 1
        else:
            group.open += 1
        if paid <= 0 and answer in ("no", "later"):
            result.reasons.setdefault(row.get("reason") or "(no reason written)", Counter())[group_name] += 1
    return result


def _amount(value: float) -> str:
    return f"{value:,.0f}" if value == int(value) else f"{value:,.2f}"


def tally_report(result: Tally, since: str | None, by: str = "group") -> str:
    total = result.total
    lines = [f"CONTACTS{f' since {since}' if since else ''}: {total.contacts}"]
    if not total.contacts:
        return "\n".join(lines + ["Nothing to count yet."])
    lines.append(f"{by} | contacts | shown | paid | no | later | open | money")
    for name, group in sorted(result.groups.items()):
        lines.append(f"{name} | {group.contacts} | {group.shown} | {group.paid} | {group.no} | {group.later} | {group.open} | {_amount(group.money)}")
    lines.append(f"ALL | {total.contacts} | {total.shown} | {total.paid} | {total.no} | {total.later} | {total.open} | {_amount(total.money)}")
    refused = total.no + total.later
    if refused:
        lines.append(f"REASONS for no (n = {refused}; 'later' counts as no until money arrives):")
        by_count = sorted(result.reasons.items(), key=lambda item: (-sum(item[1].values()), item[0]))
        for reason, where in by_count:
            split = ", ".join(f"{name} {count}" for name, count in sorted(where.items()))
            lines.append(f"  {sum(where.values())} x {reason} ({split})")
    few = [name for name, group in sorted(result.groups.items()) if group.contacts < FEW]
    if few:
        lines.append(f"FEW CASES (under {FEW} contacts, a hint and not a finding): {', '.join(few)}")
    if total.paid < FEW:
        lines.append(f"FEW PAYMENTS ({total.paid} in all): do not rank groups on them.")
    return "\n".join(lines)


def _plain(number: str) -> str:
    return number.replace(",", "").rstrip(".")


def numbers_in(text: str, with_small: bool) -> list[tuple[int, str, str]]:
    """(line, as written, plain digits) for each number. Bare single digits and bare years are skipped."""
    found = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for match in _NUMBER.finditer(_NOT_CLAIMS.sub(" ", line)):
            currency, number, percent = match.group(1), match.group(2), match.group(3)
            plain = _plain(number)
            marked = bool(currency or percent)
            if not with_small and not marked:
                if len(plain) == 1 or (plain.isdigit() and 1900 <= int(plain) <= 2100):
                    continue
            found.append((line_number, match.group(0).strip(), plain))
    return found


def may_say(claims_page: str) -> str:
    """The part of claims.md that backs a draft: everything before its first `## ` heading."""
    kept = []
    for line in claims_page.splitlines():
        if line.startswith("## "):
            break
        kept.append(line)
    return "\n".join(kept)


def unbacked(draft: str, backing: str) -> list[tuple[int, str]]:
    known = {plain for _, _, plain in numbers_in(backing, with_small=True)}
    return [(line, written) for line, written, plain in numbers_in(draft, with_small=False) if plain not in known]


def piped_text() -> str:
    """Text piped in, read as UTF-8 whatever the console's own encoding is."""
    raw = getattr(sys.stdin, "buffer", None)
    return raw.read().decode("utf-8-sig") if raw is not None else sys.stdin.read()


def _desk_or_exit(start: Path) -> Path:
    desk = find_desk(start)
    if desk is None:
        sys.exit("NO DESK here. Run: desk.py init")
    return desk


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="The marketing manager's desk.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("where", help="print the desk's folder, or NO DESK")
    init = commands.add_parser("init", help="create the desk; never overwrites a file")
    init.add_argument("--at", help="the desk's folder (default: marketing)")
    count = commands.add_parser("tally", help="count private/contacts.csv by group")
    count.add_argument("--since", help="only rows from this date on, YYYY-MM-DD")
    count.add_argument("--by", choices=("group", "channel"), default="group", help="what to count by (default: group)")
    check = commands.add_parser("claims", help="list a draft's numbers that the first table of claims.md does not hold")
    check.add_argument("draft", help="a file, or - to read the text from standard input")
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    start = Path.cwd()

    if args.command == "where":
        desk = find_desk(start)
        print(f"DESK: {desk}" if desk else "NO DESK")
        return 0
    if args.command == "init":
        desk = Path(args.at) if args.at else find_desk(start) or start / DEFAULT_FOLDER
        made = create_desk(desk)
        print(f"DESK: {desk}")
        print("created: " + ", ".join(made) if made else "nothing new: every file was already there")
        return 0
    desk = _desk_or_exit(start)
    if args.command == "tally":
        print(tally_report(tally(read_contacts(desk / "private" / "contacts.csv"), args.since, args.by), args.since, args.by))
        return 0
    draft = piped_text() if args.draft == "-" else Path(args.draft).read_text(encoding="utf-8-sig")
    page = desk / "claims.md"
    missing = unbacked(draft, may_say(page.read_text(encoding="utf-8-sig")) if page.is_file() else "")
    for line, written in missing:
        print(f"NOT BACKED, line {line}: {written}")
    if missing:
        print(f"{len(missing)} number(s) are not in the 'We may say' table of claims.md. Add them there with a source, or take them out.")
        return 1
    print("Every number in the draft is in the 'We may say' table of claims.md. Names and quotes are not checked: read them.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
