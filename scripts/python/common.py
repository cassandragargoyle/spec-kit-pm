"""Shared helpers of the reference scripts: contracts and safe writing"""

from __future__ import annotations

import json
from pathlib import Path

CONTRACTS = Path(__file__).resolve().parents[2] / "contracts"


def contract_id(contract: str) -> str:
    return json.loads((CONTRACTS / contract).read_text(encoding="utf-8"))["$id"]


def contract_errors(data: object, contract: str) -> list[str]:
    """Violations of a contract of the kit, in readable form"""
    from jsonschema import Draft202012Validator, FormatChecker

    schema = json.loads((CONTRACTS / contract).read_text(encoding="utf-8"))
    errors = Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(data)
    return [f"{e.json_path}: {e.message}" for e in errors]


def write_text(path: Path, text: str) -> None:
    """Replace the file in one step, so an interrupted run leaves the old content"""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(path)
