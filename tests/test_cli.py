"""Tests of the specpm command line tool"""

from __future__ import annotations

import tomllib
from pathlib import Path

import pytest
from specify_cli import app
from specify_cli._agent_config import AGENTS
from specify_cli._assets import KIT_ITEMS
from typer.testing import CliRunner

ROOT = Path(__file__).parents[1]
runner = CliRunner()


@pytest.fixture(autouse=True)
def cwd(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.chdir(tmp_path)
    return tmp_path


def run(*args: str, code: int = 0) -> str:
    result = runner.invoke(app, list(args))
    assert result.exit_code == code, result.output
    return result.output


def test_banner_help_and_version() -> None:
    assert "Spec-Driven Project Management" in run()
    assert "init" in run("--help")
    assert run("--version").startswith("specpm ")
    assert "Kit files" in run("version")


@pytest.mark.parametrize("agent", AGENTS)
def test_init_creates_kit_and_adapter(cwd: Path, agent: str) -> None:
    run("init", "demo", "--integration", agent)
    assert all((cwd / "demo/.pm-spec" / item).exists() for item in KIT_ITEMS)
    assert not list((cwd / "demo").rglob("__pycache__"))
    adapter = (cwd / "demo" / AGENTS[agent].path.format("init")).read_text(encoding="utf-8")
    assert ".pm-spec/commands/init.md" in adapter and "Interactively initiate a new managed project" in adapter
    if agent == "gemini":
        assert "{{args}}" in tomllib.loads(adapter)["prompt"]
    assert not (cwd / "demo/specs").exists()


def test_init_installs_body_of_knowledge_and_project_profiles(cwd: Path) -> None:
    run("init", "demo", "--agent", "claude")
    kit = cwd / "demo/.pm-spec"
    assert (kit / "body-of-knowledge/techniques/pre-mortem/instructions.md").is_file()
    assert (kit / "body-of-knowledge/techniques/pre-mortem/templates/pre-mortem-record.md").is_file()
    assert len(list((kit / "body-of-knowledge").glob("*/*/manifest.json"))) == len(list((ROOT / "body-of-knowledge").glob("*/*/manifest.json")))
    assert (kit / "project-profiles/ai-innovation/lifecycle.json").is_file()
    assert (kit / "profiles/example-company/identity.yml").is_file()


def test_init_here_keeps_existing_files_unless_forced(cwd: Path) -> None:
    adapter = cwd / ".claude/skills/specpm-init/SKILL.md"
    adapter.parent.mkdir(parents=True)
    adapter.write_text("mine", encoding="utf-8")
    run("init", "--here", "--ai", "claude")
    assert adapter.read_text(encoding="utf-8") == "mine" and (cwd / ".pm-spec/README.md").is_file()
    run("init", ".", "--agent", "claude", "--force")
    assert "specpm-init" in adapter.read_text(encoding="utf-8")


def test_submodule_is_never_changed(cwd: Path) -> None:
    (cwd / ".pm-spec/commands").mkdir(parents=True)
    (cwd / ".pm-spec/.git").write_text("gitdir: ../.git/modules/.pm-spec", encoding="utf-8")
    (cwd / ".pm-spec/commands/plan.md").write_text("# Plan\n\n## Intent\n\nMake a plan.\n", encoding="utf-8")
    run("init", ".", "--agent", "claude", "--force")
    assert sorted(p.name for p in (cwd / ".pm-spec").iterdir()) == [".git", "commands"]
    assert [p.name for p in (cwd / ".claude/skills").iterdir()] == ["specpm-plan"]


def test_refusals(cwd: Path) -> None:
    (cwd / "full").mkdir()
    (cwd / "full/a.txt").write_text("x", encoding="utf-8")
    run("init", "full", "--agent", "claude", code=1)
    run("init", "demo", "--agent", "nobody", code=1)
    run("init", code=1)
    run("init", "demo", "--here", code=1)
    assert [p.name for p in cwd.iterdir()] == ["full"]


def test_check_lists_installed_commands() -> None:
    assert "run specpm init" in run("check")
    run("init", ".", "--agent", "claude")
    assert "/specpm-init" in run("check")


def test_wheel_bundles_every_kit_item() -> None:
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert set(config["tool"]["hatch"]["build"]["targets"]["wheel"]["force-include"]) == set(KIT_ITEMS)
