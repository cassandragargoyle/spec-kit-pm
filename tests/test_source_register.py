"""Tests of source_register.py: codes, restrictions, references and views"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from common import contract_errors
from source_register import CONTRACT, SETTINGS, Register, RegisterError, main, person


def write(reg: Register, name: str, **front: str) -> str:
    path = reg.root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [f'{k}: "{v}"' for k, v in front.items()]
    path.write_text("\n".join(["---", *lines, "---", "", "# Heading", ""]), encoding="utf-8")
    return name


def configure(reg: Register, **settings: object) -> None:
    data = reg.load()
    data["settings"].update(settings)
    reg.save(data)


@pytest.fixture
def reg(tmp_path: Path) -> Register:
    main(["--root", str(tmp_path / "project"), "init"])
    return Register(tmp_path / "project")


def test_original_and_conversion_share_one_code(reg: Register) -> None:
    write(reg, "documents/20260102-offer/offer v1.2.md", title="Offer 2026-01-02")
    (reg.root / "documents/20260102-offer/offer v1.2.pdf").write_bytes(b"x")
    code = reg.resolve("documents/20260102-offer/offer v1.2.md")
    assert code == reg.resolve("documents\\20260102-offer\\offer v1.2.pdf") == "S-D-001"
    source = reg.index()[code]
    assert source["label"] == "Offer" and source["date"] == "2026-01-02" and len(source["files"]) == 2


def test_later_source_takes_next_number(reg: Register) -> None:
    for day in (1, 2):
        write(reg, f"correspondence/2026010{day}0900-Hi.md", subject="Hi", **{"from": "Doe, Jane"})
    reg.sync()
    write(reg, "correspondence/202512310900-Older.md", subject="Older", **{"from": "Jane Doe"})
    reg.sync()
    known = reg.index()
    assert [known[f"S-K-00{n}"]["date"] for n in (1, 2, 3)] == ["2026-01-01", "2026-01-02", "2025-12-31"]
    assert known["S-K-003"]["label"] == "E-mail — Jane Doe 3"


def test_restriction_covers_the_whole_folder_only_where_set(reg: Register) -> None:
    configure(reg, restricted=[{"field": "level", "value": "1", "reason": "level 1",
                                "wholeFolderIn": ["documents/**"]}])
    write(reg, "documents/20260103-protocol/description.md", level="1")
    (reg.root / "documents/20260103-protocol/Protocol.pdf").write_bytes(b"x")
    write(reg, "correspondence/202601030900-Secret.md", level="1")
    write(reg, "correspondence/202601030901-Open.md", subject="Open")
    with pytest.raises(RegisterError, match="level 1"):
        reg.resolve("documents/20260103-protocol/Protocol.pdf")
    added, skipped = reg.sync()
    assert [s["title"] for s in added] == ["Open"] and len(skipped) == 3


def test_resolve_keeps_words_and_refuses_unknown_code(reg: Register) -> None:
    assert reg.resolve("decision of J. Doe, 1 January 2026") == "decision of J. Doe, 1 January 2026"
    with pytest.raises(RegisterError, match="unknown code"):
        reg.resolve("S-K-009")


def test_usage_and_check_read_json_and_markdown(reg: Register) -> None:
    write(reg, "correspondence/202601010900-Hi.md", subject="Hi")
    reg.sync()
    configure(reg, records=[{"glob": "decisions.md"}, {"glob": "tasks/*.json"}])
    (reg.root / "decisions.md").write_text("Approved.[^S-K-001] See S-K-099 and US-K-001.", encoding="utf-8")
    (reg.root / "tasks").mkdir()
    (reg.root / "tasks/tasks.json").write_text(json.dumps({"tasks": [
        {"id": 7, "notes": [{"sources": ["S-K-001"]}]},
        {"id": 8, "source": "correspondence/202601010900-Hi.md"}]}), encoding="utf-8")
    data = reg.load()
    assert reg.usage(data)["S-K-001"] == ["decisions.md", "7", "8"]
    findings = reg.validate(data)
    assert ("error", "decisions.md: unknown source code S-K-099") in findings
    assert [level for level, _ in findings] == ["error", "warning"]


def test_brief_view_hides_internal_and_subjects(reg: Register) -> None:
    write(reg, "correspondence/202601010900-Hi.md", subject="Secret subject", **{"from": "Jane Doe"})
    write(reg, "documents/legacy/offer.md", title="Old offer")
    reg.sync()
    brief = reg.file.with_name("sources-brief.md").read_text(encoding="utf-8")
    assert "S-K-001" in brief and "Secret subject" not in brief and "Old offer" not in brief
    assert "Old offer" in reg.file.with_name("sources-detailed.md").read_text(encoding="utf-8")


def test_own_text_is_marked(reg: Register) -> None:
    configure(reg, ownDomains=["acme.example"], people={"jd@acme.example": "Jane Doe"})
    write(reg, "correspondence/202601010900-Hi.md", subject="Hi", **{"from": "jd@acme.example"})
    reg.sync()
    source = reg.index()["S-K-001"]
    assert source["own"] and source["party"] == "Jane Doe"


def test_types_and_wording_are_configurable(reg: Register) -> None:
    configure(reg, codeWidth=2, types=[{"prefix": "MAIL", "title": "Pošta", "paths": ["posta/*"], "discover": True}],
              wording={"code": "Kód"})
    write(reg, "posta/20260101-a.md", title="Nabídka")
    reg.sync()
    assert list(reg.index()) == ["MAIL-01"]
    assert "| Kód |" in reg.file.with_name("sources-brief.md").read_text(encoding="utf-8")


def test_moved_file_keeps_its_code(reg: Register, capsys: pytest.CaptureFixture) -> None:
    write(reg, "documents/a.md", title="A")
    reg.sync()
    (reg.root / "documents/a.md").rename(reg.root / "documents/b.md")
    root = ["--root", str(reg.root)]
    with pytest.raises(SystemExit):
        main([*root, "check"])
    main([*root, "set", "S-D-001", "--path", "documents/b.md"])
    main([*root, "check"])
    assert "errors 0, warnings 0" in capsys.readouterr().out


def test_sync_is_repeatable_and_keeps_manual_edits(reg: Register) -> None:
    write(reg, "documents/a.md", title="A")
    reg.sync()
    main(["--root", str(reg.root), "set", "S-D-001", "--label", "Edited", "--note", "draft only"])
    before = reg.file.read_bytes()
    assert reg.sync() == ([], [])
    assert reg.file.read_bytes() == before


def test_contract(reg: Register) -> None:
    write(reg, "meetings/20260101-kickoff-minutes.md", title="Kick-off")
    reg.sync()
    data = json.loads(reg.file.read_text(encoding="utf-8"))
    assert contract_errors(data, CONTRACT) == []
    data["sources"][0]["code"] = "J1"
    assert contract_errors(data, CONTRACT)
    reg.file.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(RegisterError, match="breaks the contract"):
        reg.load()


def test_template_example_follows_the_contract() -> None:
    text = (Path(__file__).parents[1] / "templates/sources/source-register.md").read_text(encoding="utf-8")
    example = text.split("```json\n")[1].split("```")[0].replace("<YYYY-MM-DD>", "2026-01-01")
    assert contract_errors(json.loads(example), CONTRACT) == []


def test_defaults_do_not_name_an_organisation() -> None:
    assert not SETTINGS["ownDomains"] and not SETTINGS["ownPeople"] and not SETTINGS["people"]


def test_person() -> None:
    assert person("Doe, Jane") == person("Dr. Jane Doe") == person('"Jane Doe" <j@acme.example>') == "Jane Doe"
    assert person("J. Doe") == "J. Doe"
