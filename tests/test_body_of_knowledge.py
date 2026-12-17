"""Modules of the body of knowledge and project profiles follow body-of-knowledge/README.md and their contracts"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from jsonschema import Draft202012Validator

ROOT = Path(__file__).parents[1]
BOK = ROOT / "body-of-knowledge"
PROFILES = ROOT / "project-profiles"
CONTRACTS = ROOT / "contracts"
TYPE_DIRS = {
    "standard": "standards", "methodology": "methodologies", "framework": "frameworks",
    "approach": "approaches", "technique": "techniques", "tool": "tools",
}
PROFILE_KEYS = {directory: type_ for type_, directory in TYPE_DIRS.items()}
PROJECT_ARTIFACTS = ("project.md", "spec.md", "gantt.md", "risks.md", "kpis.md", "decisions.md", "tasks.md")
SECTIONS = ("Purpose", "Use when", "Do not use when", "Inputs", "Steps", "Outputs", "Checks", "Source")

MANIFESTS = sorted(BOK.glob("*/*/manifest.json"))
PROFILE_MANIFESTS = sorted(PROFILES.glob("*/manifest.json"))
LIFECYCLES = sorted(PROFILES.glob("*/lifecycle.json"))


def load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def validator(contract: str) -> Draft202012Validator:
    schema = load(CONTRACTS / f"{contract}.schema.json")
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def catalogue() -> dict[str, dict[str, Any]]:
    return {m["id"]: m for m in map(load, MANIFESTS)}


def module_link(module: dict[str, Any]) -> str:
    return f"[{module['name']}]({TYPE_DIRS[module['type']]}/{module['id']}/)"


def catalogue_row(module: dict[str, Any]) -> str:
    return f"| {module_link(module)} | {module['status']} | {module['summary']} |"


def group_row(module: dict[str, Any]) -> str:
    return f"| {module_link(module)} | {module['type']} |"


def readme_rows() -> dict[str, set[str]]:
    """Table rows of the README under each H3, keyed by the heading text"""
    rows: dict[str, set[str]] = {}
    heading = ""
    for line in (BOK / "README.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            heading = line[4:]
            rows[heading] = set()
        elif line.startswith("| [") and heading:
            rows[heading].add(line)
    return rows


def profile_errors(profile: dict[str, Any], modules: dict[str, dict[str, Any]]) -> list[str]:
    """References of a profile manifest that do not resolve to a module of the right type or to a principle"""
    errors = []
    for key, type_ in PROFILE_KEYS.items():
        for module_id in profile.get(key, []):
            if module_id not in modules:
                errors.append(f"{key}: unknown module {module_id}")
            elif modules[module_id]["type"] != type_:
                errors.append(f"{key}: {module_id} is a {modules[module_id]['type']}")
    errors += [f"principles: unknown principle {p}" for p in profile.get("principles", [])
               if not (ROOT / "principles" / f"{p}.md").is_file()]
    return errors


def test_catalogue_is_not_empty() -> None:
    assert len(MANIFESTS) > 50 and PROFILE_MANIFESTS


@pytest.mark.parametrize("path", MANIFESTS, ids=lambda p: p.parent.name)
def test_module_manifest_follows_contract_and_path(path: Path) -> None:
    module = load(path)
    assert sorted(e.message for e in validator("bok-module").iter_errors(module)) == []
    assert path.parent.relative_to(BOK) == Path(TYPE_DIRS[module["type"]], module["id"])


def test_module_identifiers_and_aliases_are_unique() -> None:
    ids = [load(p)["id"] for p in MANIFESTS]
    assert sorted(ids) == sorted(set(ids))
    names = [n for m in catalogue().values() for n in {x.lower() for x in (m["id"], m["name"], *m.get("aliases", []))}]
    assert sorted(n for n in set(names) if names.count(n) > 1) == []


@pytest.mark.parametrize("path", MANIFESTS, ids=lambda p: p.parent.name)
def test_module_references_resolve(path: Path) -> None:
    module, modules = load(path), catalogue()
    assert [m for m in module.get("compatibleWith", []) if m not in modules or m == module["id"]] == []
    assert [r for r in module.get("kitReferences", []) if not (ROOT / r).is_file()] == []


@pytest.mark.parametrize("path", MANIFESTS, ids=lambda p: p.parent.name)
def test_documented_module_has_instructions(path: Path) -> None:
    module, instructions = load(path), path.parent / "instructions.md"
    assert instructions.is_file() == (module["status"] == "documented")
    if instructions.is_file():
        lines = instructions.read_text(encoding="utf-8").splitlines()
        assert lines[0] == f"# {module['name']}"
        assert [line[3:] for line in lines if line.startswith("## ")] == list(SECTIONS)


@pytest.mark.parametrize("path", MANIFESTS, ids=lambda p: p.parent.name)
def test_artifacts_match_outputs_of_instructions(path: Path) -> None:
    module, instructions = load(path), path.parent / "instructions.md"
    if not instructions.is_file():
        return
    outputs = instructions.read_text(encoding="utf-8").split("## Outputs", 1)[1].split("\n## ", 1)[0]
    assert sorted(module.get("artifacts", [])) == sorted(a for a in PROJECT_ARTIFACTS if f"`{a}`" in outputs)


def test_no_empty_module_directory() -> None:
    assert [d for d in BOK.rglob("*") if d.is_dir() and not any(d.iterdir())] == []


def test_catalogue_tables_match_manifests() -> None:
    rows, modules = readme_rows(), catalogue().values()
    for type_, directory in TYPE_DIRS.items():
        expected = {catalogue_row(m) for m in modules if m["type"] == type_}
        assert rows.get(directory.capitalize(), set()) == expected, directory


def test_overview_by_approach_matches_manifests() -> None:
    rows, modules = readme_rows(), catalogue().values()
    groups = {g for m in modules for g in m.get("approachGroups", [])}
    headings = {h.split("`")[1]: h for h in rows if "`" in h}
    assert set(headings) == groups
    for group, heading in headings.items():
        assert rows[heading] == {group_row(m) for m in modules if group in m.get("approachGroups", [])}, group


@pytest.mark.parametrize("path", PROFILE_MANIFESTS, ids=lambda p: p.parent.name)
def test_profile_follows_contract_and_resolves(path: Path) -> None:
    profile = load(path)
    assert sorted(e.message for e in validator("project-profile").iter_errors(profile)) == []
    assert profile["id"] == path.parent.name
    assert profile_errors(profile, catalogue()) == []
    assert (path.parent / "README.md").is_file()


def test_profile_with_unknown_module_is_detected() -> None:
    profile = {"id": "broken", "techniques": ["pre-mortem", "no-such-module"], "frameworks": ["pre-mortem"],
               "principles": ["no-such-principle"]}
    assert profile_errors(profile, catalogue()) == [
        "frameworks: pre-mortem is a technique",
        "techniques: unknown module no-such-module",
        "principles: unknown principle no-such-principle",
    ]


@pytest.mark.parametrize("path", LIFECYCLES, ids=lambda p: p.parent.name)
def test_lifecycle_follows_contract_and_profile(path: Path) -> None:
    lifecycle, profile = load(path), load(path.parent / "manifest.json")
    assert sorted(e.message for e in validator("project-profile-lifecycle").iter_errors(lifecycle)) == []
    assert lifecycle["profile"] == profile["id"]
    composed = {m for key in PROFILE_KEYS for m in profile.get(key, [])}
    phases = [p["id"] for p in lifecycle["phases"]]
    gates = [g["id"] for g in lifecycle.get("gates", [])]
    assert len(set(phases)) == len(phases) and len(set(gates)) == len(gates)
    assert [m for p in lifecycle["phases"] for m in p["modules"] if m not in composed] == []
    assert [g["after"] for g in lifecycle.get("gates", []) if g["after"] not in phases] == []


def test_only_known_profile_files() -> None:
    allowed = {"manifest.json", "lifecycle.json", "README.md", "README.cs.md"}
    assert [p for p in PROFILES.glob("*/*") if p.name not in allowed] == []


def test_organisation_profiles_stay_separate() -> None:
    assert list((ROOT / "profiles").glob("*/manifest.json")) == []
