"""Every principle has the format described in principles/README.md"""

from __future__ import annotations

from pathlib import Path

import pytest
from source_register import front_matter

PRINCIPLES = Path(__file__).parents[1] / "principles"
FILES = sorted(p for p in PRINCIPLES.glob("*.md") if p.name != "README.md" and not p.name.endswith(".cs.md"))
TRANSLATIONS = sorted(PRINCIPLES.glob("*.cs.md"))
SECTIONS = ("Statement", "Why", "Use when", "Do not use when", "Steps", "Checks", "Failure modes", "Record")


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_principle_format(path: Path) -> None:
    fields, lines = front_matter(path), path.read_text(encoding="utf-8").splitlines()
    assert fields["id"] == path.stem and fields["name"] and fields["updated"]
    assert fields["status"] in ("draft", "active", "retired")
    assert [s for s in SECTIONS if f"## {s}" not in lines] == []


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_catalogue_shows_the_same_status(path: Path) -> None:
    fields = front_matter(path)
    row = f"| [{fields['name']}]({path.name}) | {fields['status']} |"
    assert row in (PRINCIPLES / "README.md").read_text(encoding="utf-8")


def test_aliases_are_unambiguous() -> None:
    names = []
    for path in FILES:
        fields = front_matter(path)
        aliases = [a.strip() for a in fields["aliases"].strip("[]").split(",")]
        names += {n.lower() for n in [fields["id"], fields["name"], *aliases]}
    assert sorted(names) == sorted(set(names))


def outline(path: Path) -> list[tuple[int, int, int]]:
    """Shape of every section: heading level, list items, table rows; text inside code blocks is skipped"""
    shape: list[list[int]] = []
    fenced = False
    for line in path.read_text(encoding="utf-8").splitlines():
        fenced ^= line.startswith("```")
        if fenced:
            continue
        if line.startswith("#"):
            shape.append([line.index(" "), 0, 0])
        elif shape:
            shape[-1][1] += line.startswith("- ") or line[:1].isdigit()
            shape[-1][2] += line.startswith("|")
    return [tuple(s) for s in shape]


@pytest.mark.parametrize("path", TRANSLATIONS, ids=lambda p: p.stem)
def test_translation_yields_to_english_and_is_complete(path: Path) -> None:
    fields = front_matter(path)
    original = path.with_name(fields["translation_of"])
    assert fields["authoritative"] == "false" and original.name in fields["precedence"]
    if original.name != "README.md":
        source = front_matter(original)
        assert (fields["id"], fields["name"], fields["translated"]) == (source["id"], source["name"], source["updated"])
    assert outline(path) == outline(original)
