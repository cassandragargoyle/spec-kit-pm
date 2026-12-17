"""Supported agents and the adapters of /specpm commands generated for them.

The layout is specified in commands/README.md. An adapter only points to the specification
of the command, so it does not have to change when the specification does.
"""

from __future__ import annotations

import json
import re
import shutil
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

KIT_DIR = ".pm-spec"


@dataclass(frozen=True)
class Command:
    """One command specification of the kit"""

    name: str
    description: str


@dataclass(frozen=True)
class Agent:
    title: str
    executable: str
    path: str
    invocation: str
    render: Callable[[Command], str]

    def installed(self) -> bool:
        return shutil.which(self.executable) is not None


def _instructions(command: Command, arguments: str) -> str:
    spec = f"{KIT_DIR}/commands/{command.name}.md"
    return (
        f"Adapter of the agent-agnostic command specification `{spec}`.\n\n"
        f"1. Read `{spec}` completely and follow its procedure, gate rules, and outputs. "
        "Do not change them; on conflict the specification wins.\n"
        f"2. Resolve relative links in the specification from `{KIT_DIR}/commands/`.\n"
        "3. Talk to the user in their `Display Language` when `CLAUDE.local.md` sets one.\n\n"
        f"User input: {arguments}\n"
    )


def _claude(command: Command) -> str:
    return (f"---\nname: specpm-{command.name}\ndescription: {json.dumps(command.description, ensure_ascii=False)}\n"
            f"---\n\n# /specpm-{command.name}\n\n{_instructions(command, '$ARGUMENTS')}")


def _copilot(command: Command) -> str:
    return (f"---\ndescription: {json.dumps(command.description, ensure_ascii=False)}\n---\n\n"
            f"# /specpm.{command.name}\n\n{_instructions(command, '${input:request}')}")


def _gemini(command: Command) -> str:
    return (f"description = {json.dumps(command.description, ensure_ascii=False)}\n\n"
            f'prompt = """\n{_instructions(command, "{{args}}")}"""\n')


AGENTS = {
    "claude": Agent("Claude Code", "claude", ".claude/skills/specpm-{}/SKILL.md", "/specpm-{}", _claude),
    "copilot": Agent("GitHub Copilot", "copilot", ".github/prompts/specpm.{}.prompt.md", "/specpm.{}", _copilot),
    "gemini": Agent("Gemini CLI", "gemini", ".gemini/commands/specpm/{}.toml", "/specpm:{}", _gemini),
}


def load_commands(kit: Path) -> list[Command]:
    """Commands specified by the kit; the description is the first paragraph of Intent"""
    out = []
    for path in sorted((kit / "commands").glob("*.md")):
        if path.name == "README.md":
            continue
        intent = re.search(r"^## Intent\s+(.+?)(?:\n\s*\n|\Z)", path.read_text(encoding="utf-8"), re.M | re.S)
        text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", intent[1] if intent else f"Run the {path.stem} command")
        out.append(Command(path.stem, " ".join(text.split())))
    return out
