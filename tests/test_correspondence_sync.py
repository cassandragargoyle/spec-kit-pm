"""Tests of correspondence_sync.py on generated .eml messages"""

from __future__ import annotations

from email.message import EmailMessage
from pathlib import Path

import pytest
from correspondence_sync import main
from source_register import Register, front_matter
from source_register import main as register_main


def mail(folder: Path, name: str, message_id: str | None = "<1@acme.example>", html: bool = False) -> Path:
    message = EmailMessage()
    message["From"] = '"Doe, Jane" <jane@acme.example>'
    message["To"] = "john@client.example"
    message["Subject"] = "Re: Offer / 2"
    message["Date"] = "Thu, 01 Jan 2026 09:05:00 +0100"
    if message_id:
        message["Message-ID"] = message_id
    if html:
        message.set_content("<style>p{}</style><p>Žluťoučký</p><p>kůň</p>", subtype="html")
    else:
        message.set_content("Hello\n\n\n\nJane")
    message.add_attachment(b"x", maintype="application", subtype="pdf", filename="offer.pdf")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_bytes(bytes(message))
    return path


def test_take_over_convert_and_register(tmp_path: Path) -> None:
    root, inbox = tmp_path / "project", tmp_path / "inbox"
    original = mail(inbox, "a.eml").read_bytes()
    mail(inbox, "copy of a.eml")
    main(["--root", str(root), "--from", str(inbox)])
    folder = root / "correspondence"
    assert sorted(p.name for p in folder.iterdir()) == ["202601010905-Re Offer 2.eml", "202601010905-Re Offer 2.md"]
    assert (folder / "202601010905-Re Offer 2.eml").read_bytes() == original
    fields = front_matter(folder / "202601010905-Re Offer 2.md")
    assert fields["message_id"] == "<1@acme.example>" and fields["attachments"] == '["offer.pdf"]'

    register_main(["--root", str(root), "init"])
    register_main(["--root", str(root), "sync"])
    source = Register(root).index()["S-K-001"]
    assert source["party"] == "Jane Doe" and source["extracted"] and source["path"].endswith(".eml")


def test_repeated_run_changes_nothing(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    mail(tmp_path / "inbox", "a.eml", message_id=None)
    args = ["--root", str(tmp_path), "--from", str(tmp_path / "inbox")]
    main(args)
    note = next((tmp_path / "correspondence").glob("*.md"))
    note.write_text(note.read_text(encoding="utf-8") + "\nManual note\n", encoding="utf-8")
    main(args)
    main([*args, "--check"])
    assert capsys.readouterr().out.count("New 0, conversions 0, errors 0") == 2
    assert "Manual note" in note.read_text(encoding="utf-8")


def test_same_minute_and_subject_are_two_messages(tmp_path: Path) -> None:
    mail(tmp_path / "inbox", "a.eml")
    mail(tmp_path / "inbox", "b.eml", message_id="<2@acme.example>")
    main(["--root", str(tmp_path), "--from", str(tmp_path / "inbox")])
    assert len(list((tmp_path / "correspondence").glob("*.eml"))) == 2


def test_check_writes_nothing(tmp_path: Path) -> None:
    mail(tmp_path / "inbox", "a.eml")
    with pytest.raises(SystemExit):
        main(["--root", str(tmp_path), "--from", str(tmp_path / "inbox"), "--check"])
    assert not (tmp_path / "correspondence").exists()


def test_html_only_body(tmp_path: Path) -> None:
    path = mail(tmp_path / "correspondence", "202601010905-a.eml", html=True)
    main(["--root", str(tmp_path)])
    text = path.with_suffix(".md").read_text(encoding="utf-8")
    assert "Žluťoučký\n\nkůň" in text and "p{}" not in text


def test_damaged_message_does_not_stop_the_others(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    mail(tmp_path / "inbox", "a.eml")
    (tmp_path / "inbox/broken.msg").write_bytes(b"not a message")
    with pytest.raises(SystemExit):
        main(["--root", str(tmp_path), "--from", str(tmp_path / "inbox")])
    assert "error: broken.msg" in capsys.readouterr().out
    assert len(list((tmp_path / "correspondence").glob("*.md"))) == 1
