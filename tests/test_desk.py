"""Tests of scripts/desk.py. Run: python -m pytest tests"""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "marketing-manager" / "scripts" / "desk.py"
_spec = importlib.util.spec_from_file_location("desk", SCRIPT)
desk = importlib.util.module_from_spec(_spec)
import sys  # noqa: E402

sys.modules["desk"] = desk
_spec.loader.exec_module(desk)


@pytest.fixture()
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.chdir(tmp_path)
    return tmp_path


def run(*args: str) -> int:
    try:
        return desk.main(list(args))
    except SystemExit as stop:
        return 1 if isinstance(stop.code, str) else int(stop.code or 0)


def write_contacts(project: Path, *rows: str) -> None:
    lines = [",".join(desk.CONTACT_COLUMNS), *rows]
    (project / "marketing" / "private" / "contacts.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_no_desk_is_said_plainly(project: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run("where") == 0
    assert capsys.readouterr().out.strip() == "NO DESK"


def test_init_creates_the_desk_and_hides_private_from_git(project: Path) -> None:
    assert run("init") == 0
    made = project / "marketing"
    for name in desk.TEMPLATES:
        assert (made / name).is_file(), name
    assert (made / "weekly").is_dir()
    assert (made / "private" / ".gitignore").read_text(encoding="utf-8") == "*\n"
    assert (made / "private" / "contacts.csv").read_text(encoding="utf-8").strip() == ",".join(desk.CONTACT_COLUMNS)
    assert desk.find_desk(project) == made


def test_init_never_overwrites(project: Path) -> None:
    run("init")
    page = project / "marketing" / "desk.md"
    page.write_text("# Marketing desk\n\nours\n", encoding="utf-8")
    assert run("init") == 0
    assert "ours" in page.read_text(encoding="utf-8")


def test_a_desk_beside_the_business_papers_is_found(project: Path) -> None:
    assert run("init", "--at", os.path.join("founder", "marketing")) == 0
    assert desk.find_desk(project) == project / "founder" / "marketing"


def test_a_folder_named_marketing_without_the_mark_is_not_a_desk(project: Path) -> None:
    (project / "marketing").mkdir()
    (project / "marketing" / "desk.md").write_text("# Some other page\n", encoding="utf-8")
    assert desk.find_desk(project) is None


def test_tally_counts_groups_money_and_reasons(project: Path, capsys: pytest.CaptureFixture[str]) -> None:
    run("init")
    write_contacts(
        project,
        "2027-01-04,A,brokers,visit,yes,yes,,,1999,",
        "2027-01-04,B,brokers,visit,yes,no,too dear,it costs too much for me,,",
        "2027-01-05,C,shops,visit,yes,later,too dear,maybe next month,,",
        "2027-01-05,D,shops,visit,no,,,,,",
        '2027-01-06,E,shops,visit,yes,yes,,,"₹1,999",',
    )
    capsys.readouterr()
    assert run("tally") == 0
    out = capsys.readouterr().out
    assert "CONTACTS: 5" in out
    assert "brokers | 2 | 2 | 1 | 1 | 0 | 0 | 1,999" in out
    assert "shops | 3 | 2 | 1 | 0 | 1 | 1 | 1,999" in out
    assert "ALL | 5 | 4 | 2 | 1 | 1 | 1 | 3,998" in out
    assert "2 x too dear (brokers 1, shops 1)" in out
    assert "FEW CASES" in out and "brokers" in out
    assert "FEW PAYMENTS (2 in all)" in out


def test_tally_since_leaves_older_rows_out(project: Path, capsys: pytest.CaptureFixture[str]) -> None:
    run("init")
    write_contacts(project, "2027-01-04,A,brokers,visit,yes,no,x,,,", "2027-01-11,B,brokers,visit,yes,no,y,,,")
    capsys.readouterr()
    run("tally", "--since", "2027-01-10")
    out = capsys.readouterr().out
    assert "CONTACTS since 2027-01-10: 1" in out
    assert "1 x y (brokers 1)" in out and "1 x x" not in out


def test_a_promise_without_money_is_not_a_payment() -> None:
    result = desk.tally([{"group": "g", "answer": "yes", "paid": "", "shown": "yes"}])
    assert result.groups["g"].paid == 0
    assert result.groups["g"].open == 1


def test_claims_names_the_number_nobody_backed(project: Path, capsys: pytest.CaptureFixture[str]) -> None:
    run("init")
    page = "| 10 videos for ₹199 | pricing.md | 1 Jan |\n\n## We may not say\n\n| 5,000 shops | nobody counted |\n"
    (project / "marketing" / "claims.md").write_text(page, encoding="utf-8")
    (project / "marketing" / "context.md").write_text("A rival charges 40% less.\n", encoding="utf-8")
    draft = project / "post.md"
    draft.write_text("10 videos for ₹199.\nTrusted by 5,000 shops since 2026. Save 40%.\n", encoding="utf-8")
    capsys.readouterr()
    assert run("claims", str(draft)) == 1
    out = capsys.readouterr().out
    assert "line 2: 5,000" in out
    assert "line 2: 40%" in out
    assert "199" not in out.split("number(s)")[0].replace("line 2", "")
    assert "2026" not in out


def test_claims_passes_a_backed_draft(project: Path, capsys: pytest.CaptureFixture[str]) -> None:
    run("init")
    (project / "marketing" / "claims.md").write_text("The first 3 videos are free. A pack of 10 costs ₹199.\n", encoding="utf-8")
    draft = project / "post.md"
    draft.write_text("3 free videos, then 10 for ₹199.\n", encoding="utf-8")
    capsys.readouterr()
    assert run("claims", str(draft)) == 0
    assert "Names and quotes are not checked" in capsys.readouterr().out


def test_dates_and_times_in_a_draft_are_not_claims(project: Path, capsys: pytest.CaptureFixture[str]) -> None:
    run("init")
    draft = project / "post.md"
    draft.write_text("Open from 8 to 12 March 2027, 12:15 to 13:00. Written 2027-03-15, sent March 15.\n", encoding="utf-8")
    capsys.readouterr()
    assert run("claims", str(draft)) == 0


def test_init_makes_a_folder_for_drafts_that_name_nobody(project: Path) -> None:
    run("init")
    assert (project / "marketing" / "drafts").is_dir()
    assert (project / "marketing" / "private" / "drafts").is_dir()


def test_tally_by_channel(project: Path, capsys: pytest.CaptureFixture[str]) -> None:
    run("init")
    write_contacts(project, "2027-01-04,A,brokers,studio one,yes,no,x,,,", "2027-01-04,B,shops,studio two,yes,no,x,,,")
    capsys.readouterr()
    assert run("tally", "--by", "channel") == 0
    out = capsys.readouterr().out
    assert "channel | contacts" in out
    assert "studio one | 1 | 1 | 0 | 1" in out
    assert "2 x x (studio one 1, studio two 1)" in out


def test_claims_reads_piped_text(project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    import io

    run("init")
    monkeypatch.setattr("sys.stdin", io.StringIO("Trusted by 5,000 freelancers."))
    capsys.readouterr()
    assert run("claims", "-") == 1
    assert "5,000" in capsys.readouterr().out


def test_piped_text_is_read_as_utf8_whatever_the_console(project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    import io

    run("init")
    console = io.TextIOWrapper(io.BytesIO("Only ₹1,999 a month.".encode("utf-8")), encoding="cp1252")
    monkeypatch.setattr("sys.stdin", console)
    capsys.readouterr()
    assert run("claims", "-") == 1
    assert "1,999" in capsys.readouterr().out


def test_commands_that_need_a_desk_say_so(project: Path) -> None:
    assert run("tally") == 1
