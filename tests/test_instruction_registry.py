"""Tests of instruction_registry.py: issuing, retiring and checking identifiers"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from common import contract_errors
from instruction_registry import CONTRACT, Registry, RegistryError, main


@pytest.fixture
def reg(tmp_path: Path) -> Registry:
    main(["--root", str(tmp_path), "init", "METHOD.md"])
    return Registry(tmp_path)


def text(reg: Registry, *lines: str) -> None:
    (reg.root / "METHOD.md").write_text("\n".join(lines), encoding="utf-8")


def findings(reg: Registry, *citing: Path) -> list[str]:
    return [f"{level}: {line}" for level, line in reg.validate(reg.load(), list(citing))]


def test_issue_write_and_sync(reg: Registry) -> None:
    rule = reg.add("0", "Actors", "Name the actor")
    test = reg.add("0", "Checks", "No unnamed actor", verifies=["MI-0001"])
    assert (rule["id"], test["id"]) == ("MI-0001", "MI-T-0001")
    text(reg, "# Method")
    assert len([f for f in findings(reg) if "missing in its document" in f]) == 2
    text(reg, "# Method", "**MI-0001** Name the actor", "**MI-T-0001** verifies MI-0001")
    assert reg.sync() == ["MI-0001", "MI-T-0001"]
    assert findings(reg) == []
    assert reg.entries(reg.load())["MI-0001"]["line"] == 2


def test_retired_number_is_not_reused(reg: Registry) -> None:
    reg.add("0", "A", "First")
    reg.add("0", "A", "Check", verifies=["MI-0001"])
    assert reg.retire("MI-0001", "merged") == ["MI-T-0001"]
    assert reg.add("0", "A", "Second")["id"] == "MI-0002"
    text(reg, "MI-T-0001", "MI-0002")
    reg.sync()
    assert findings(reg) == ["error: MI-T-0001 verifies retired MI-0001"]
    with pytest.raises(RegistryError, match="retired"):
        reg.add("0", "A", "Check", verifies=["MI-0001"])


def test_check_finds_collisions_and_unknown_identifiers(reg: Registry) -> None:
    reg.add("0", "A", "First")
    data = reg.load()
    data["areas"]["0"]["next_free"]["MI"] = 1
    reg.save(data)
    text(reg, "MI-0001 MI-0009 MI-0076a MI-12")
    reg.sync()
    found = "\n".join(findings(reg))
    assert "would reissue a number" in found and "MI-0009 is not registered" in found
    assert "malformed identifier MI-0076a" in found and "malformed identifier MI-12" in found
    assert reg.add("0", "A", "Second")["id"] == "MI-0002"


def test_citations_in_other_documents(reg: Registry) -> None:
    reg.add("0", "A", "First")
    reg.retire("MI-0001")
    text(reg, "")
    review = reg.root / "review.md"
    review.write_text("Breaks MI-0001 and MI-0002.", encoding="utf-8")
    assert [f.split(":")[0] for f in findings(reg, review)] == ["warning", "error"]


def test_position_stays_with_the_definition(reg: Registry) -> None:
    reg.add("0", "A", "First")
    text(reg, "", "", "", "", "MI-0001 the rule")
    reg.sync()
    text(reg, "see MI-0001", "", "", "", "", "MI-0001 the rule")
    reg.sync()
    assert reg.entries(reg.load())["MI-0001"]["line"] == 6


def test_missing_document_is_reported_not_failed(reg: Registry) -> None:
    reg.add("0", "A", "First")
    assert [f.split(":")[0] for f in findings(reg)] == ["warning"]


def test_contract(reg: Registry) -> None:
    reg.add("0", "A", "First")
    data = json.loads(reg.file.read_text(encoding="utf-8"))
    assert contract_errors(data, CONTRACT) == []
    untested = {**data["areas"]["0"], "tests": [{"id": "MI-T-0001", "section": "", "statement": "x", "line": 1}]}
    assert contract_errors({**data, "areas": {"0": untested}}, CONTRACT)
    data["areas"]["0"]["instructions"][0]["typo"] = 1
    assert contract_errors(data, CONTRACT)


def test_template_example_follows_the_contract() -> None:
    template = Path(__file__).parents[1] / "templates/methodology/instruction-registry.md"
    example = template.read_text(encoding="utf-8").split("```json\n")[1].split("```")[0]
    assert contract_errors(json.loads(example.replace("<YYYY-MM-DD>", "2026-01-01")), CONTRACT) == []
