# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "jsonschema>=4.23",
# ]
# ///
"""Registry of methodology rules (MI-XNNN) and their tests (MI-T-XNNN).

Methodology: templates/methodology/instruction-registry.md
Contract:    contracts/instruction-registry.schema.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

from common import contract_errors, contract_id, write_text

CONTRACT = "instruction-registry.schema.json"
DEFAULT_FILE = "docs/contributing/MI-REGISTRY.json"
SERIES = {"MI": "instructions", "MI-T": "tests"}
IDENTIFIER = re.compile(r"(?<![\w-])MI-(?:T-)?[0-9A-Z]\d{3}(?!\w)")
MALFORMED = re.compile(r"(?<![\w-])MI-(?:T-)?(?:[0-9A-Z]\d{3}\w+|\d{1,3}(?!\w))")


class RegistryError(Exception):
    """A request the registry has to refuse; the message is meant for the user"""


def retired(entry: dict) -> bool:
    return entry.get("status") == "retired"


class Registry:
    """Registry of one repository; document paths count from its root"""

    def __init__(self, root: Path | str, file: Path | str = DEFAULT_FILE) -> None:
        self.root = Path(root).resolve()
        self.file = (self.root / file).resolve()

    def load(self) -> dict:
        if not self.file.is_file():
            raise RegistryError(f"{self.file} does not exist, run init first")
        try:
            data = json.loads(self.file.read_text(encoding="utf-8"))
        except ValueError as error:
            raise RegistryError(f"{self.file} is not valid JSON: {error}") from error
        errors = contract_errors(data, CONTRACT)
        if errors:
            raise RegistryError(f"{self.file} breaks the contract:\n  " + "\n  ".join(errors))
        return data

    def save(self, data: dict) -> None:
        data["updated"] = date.today().isoformat()
        for area in data["areas"].values():
            area["counts"] = {series: len(area[key]) for series, key in SERIES.items()}
        errors = contract_errors(data, CONTRACT)
        if errors:
            raise RegistryError("refusing to save, the contract would be broken:\n  " + "\n  ".join(errors))
        write_text(self.file, json.dumps(data, ensure_ascii=False, indent=2) + "\n")

    @staticmethod
    def entries(data: dict) -> dict[str, dict]:
        return {e["id"]: e for area in data["areas"].values() for key in SERIES.values() for e in area[key]}

    @staticmethod
    def document(area: dict, entry: dict) -> str | None:
        index = entry.get("document", 0)
        return area["documents"][index] if index < len(area["documents"]) else None

    def add(self, area_name: str, section: str, statement: str, document: int = 0,
            verifies: list[str] | None = None) -> dict:
        """Issue the next number; a test is an entry that verifies something"""
        data = self.load()
        area, series = data["areas"].get(area_name), "MI-T" if verifies else "MI"
        if area is None:
            raise RegistryError(f"unknown area {area_name}, known: {', '.join(data['areas'])}")
        if not 0 <= document < len(area["documents"]):
            raise RegistryError(f"area {area_name} has no document {document}")
        known = self.entries(data)
        for rule in verifies or []:
            if rule not in known or retired(known[rule]):
                raise RegistryError(f"cannot verify {rule}: unknown or retired")
        # next_free may be behind when an entry was added by hand
        number = max([1, area["next_free"][series], *(int(e["id"][-3:]) + 1 for e in area[SERIES[series]])])
        if number > 999:
            raise RegistryError(f"area {area_name} has no free {series} number, open a new area")
        entry = {"id": f"{series}-{area_name}{number:03d}", "section": section, "statement": statement, "line": None}
        if verifies:
            entry["verifies"] = verifies
        if document:
            entry["document"] = document
        area[SERIES[series]].append(entry)
        area["next_free"][series] = number + 1
        self.save(data)
        return entry

    def retire(self, identifier: str, reason: str | None = None) -> list[str]:
        """Mark an entry as retired; returns active tests that still verify it"""
        data = self.load()
        entry = self.entries(data).get(identifier)
        if not entry:
            raise RegistryError(f"unknown identifier {identifier}")
        entry["status"] = "retired"
        if reason:
            notes = data["areas"][identifier[-4]].setdefault("notes", [])
            notes.append(f"{date.today().isoformat()}: {identifier} retired: {reason}")
        self.save(data)
        return [t["id"] for area in data["areas"].values() for t in area["tests"]
                if identifier in t["verifies"] and not retired(t)]

    def positions(self, data: dict) -> tuple[dict[str, int | None], list[str]]:
        """Current line of every active entry, and the documents that could be read"""
        found: dict[str, dict[str, list[int]]] = {}
        for name in {d for area in data["areas"].values() for d in area["documents"]}:
            path = self.root / name
            if path.is_file():
                found[name] = {}
                for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
                    for identifier in IDENTIFIER.findall(line):
                        found[name].setdefault(identifier, []).append(number)
        current: dict[str, int | None] = {}
        for area in data["areas"].values():
            for entry in (e for key in SERIES.values() for e in area[key] if not retired(e)):
                document = self.document(area, entry)
                if document in found:
                    # a rule may also be cited elsewhere in the text: stay closest to the known position
                    last = entry["line"] or 0
                    current[entry["id"]] = min(found[document].get(entry["id"], []),
                                               key=lambda n: abs(n - last), default=None)
        return current, sorted(found)

    def sync(self) -> list[str]:
        """Refresh the recorded lines; returns identifiers whose line changed"""
        data = self.load()
        current, _ = self.positions(data)
        changed = []
        for identifier, entry in self.entries(data).items():
            line = current.get(identifier)
            if line and line != entry["line"]:
                entry["line"] = line
                changed.append(identifier)
        if changed:
            self.save(data)
        return changed

    def validate(self, data: dict, citing: list[Path] | None = None) -> list[tuple[str, str]]:
        """Findings as (error | warning, text)"""
        out: list[tuple[str, str]] = []
        known = self.entries(data)
        current, readable = self.positions(data)
        for name, area in data["areas"].items():
            out += self.validate_area(name, area, known)
            out += [("warning", f"document is not available, its rules were not checked: {d}")
                    for d in area["documents"] if d not in readable]
        for identifier, line in current.items():
            recorded = known[identifier]["line"]
            if line is None:
                out.append(("error", f"{identifier} is active but missing in its document"))
            elif line != recorded:
                out.append(("warning", f"{identifier} is on line {line}, recorded {recorded} (run sync)"))
        texts = [(name, self.root / name) for name in readable] + [(str(path), path) for path in citing or []]
        for name, path in texts:
            text = path.read_text(encoding="utf-8")
            for identifier in dict.fromkeys(IDENTIFIER.findall(text)):
                if identifier not in known:
                    out.append(("error", f"{name}: {identifier} is not registered"))
                elif retired(known[identifier]):
                    out.append(("warning", f"{name}: refers to retired {identifier}"))
            for identifier in dict.fromkeys(MALFORMED.findall(text)):
                out.append(("error", f"{name}: malformed identifier {identifier}"))
        return out

    def validate_area(self, name: str, area: dict, known: dict[str, dict]) -> list[tuple[str, str]]:
        out: list[tuple[str, str]] = []
        for series, key in SERIES.items():
            ids = [e["id"] for e in area[key]]
            out += [("error", f"{i} is registered twice") for i in sorted({i for i in ids if ids.count(i) > 1})]
            out += [("error", f"{i} does not belong to area {name}") for i in ids if i[-4] != name]
            highest = max((int(i[-3:]) for i in ids), default=0)
            if area["next_free"][series] <= highest:
                out.append(("error", f"area {name}: next_free {series} would reissue a number, "
                                     f"it must be at least {highest + 1}"))
            if "counts" in area and area["counts"][series] != len(ids):
                out.append(("error", f"area {name}: counts {series} is {area['counts'][series]}, "
                                     f"registered {len(ids)}"))
            out += [("error", f"{e['id']}: area {name} has no document {e['document']}")
                    for e in area[key] if self.document(area, e) is None]
        for test in (t for t in area["tests"] if not retired(t)):
            for rule in test["verifies"]:
                if rule not in known:
                    out.append(("error", f"{test['id']} verifies unknown {rule}"))
                elif retired(known[rule]):
                    out.append(("error", f"{test['id']} verifies retired {rule}"))
        return out


# ------------------------------------------------------------------ commands

def cmd_init(reg: Registry, args: argparse.Namespace) -> None:
    if reg.file.exists():
        raise RegistryError(f"{reg.file} already exists")
    area = {"name": args.name or reg.root.name, "documents": args.document,
            "next_free": {"MI": 1, "MI-T": 1}, "instructions": [], "tests": []}
    reg.save({"$schema": contract_id(CONTRACT), "version": 1, "title": "Methodological instruction registry",
              "updated": "", "areas": {args.area: area}})
    print(f"Created {reg.file}")


def cmd_add(reg: Registry, args: argparse.Namespace) -> None:
    entry = reg.add(args.area, args.section, args.statement, args.document, args.verifies)
    print(f"{entry['id']}\nWrite it next to the rule in the methodology, then run sync")


def cmd_retire(reg: Registry, args: argparse.Namespace) -> None:
    tests = reg.retire(args.id, args.reason)
    print(f"{args.id} retired, remove it from the methodology")
    if tests:
        print(f"Still verified by {', '.join(tests)}: retire these tests or point them at another rule")


def cmd_show(reg: Registry, args: argparse.Namespace) -> None:
    data = reg.load()
    entry = reg.entries(data).get(args.id)
    if not entry:
        raise RegistryError(f"unknown identifier {args.id}")
    print(f"{entry['id']}{'  [retired]' if retired(entry) else ''}  {entry['statement']}")
    print(f"  {reg.document(data['areas'][args.id[-4]], entry)}:{entry['line'] or '?'}  {entry['section']}")
    related = entry.get("verifies") or [t["id"] for a in data["areas"].values() for t in a["tests"]
                                        if args.id in t["verifies"]]
    print(f"  {'verifies' if 'verifies' in entry else 'verified by'}: {', '.join(related) or '—'}")


def cmd_list(reg: Registry, args: argparse.Namespace) -> None:
    data = reg.load()
    tested = {r for a in data["areas"].values() for t in a["tests"] if not retired(t) for r in t["verifies"]}
    for entry in reg.entries(data).values():
        is_test = "verifies" in entry
        if (args.tests and not is_test) or (args.untested and (is_test or retired(entry) or entry["id"] in tested)):
            continue
        print(f"{entry['id']:<9}  {'[retired] ' if retired(entry) else ''}{entry['statement']}")


def cmd_sync(reg: Registry, args: argparse.Namespace) -> None:
    changed = reg.sync()
    print(f"Lines updated: {len(changed)}" + (f" ({', '.join(changed)})" if changed else ""))


def cmd_check(reg: Registry, args: argparse.Namespace) -> None:
    for path in args.files:
        if not path.is_file():
            raise RegistryError(f"not a file: {path}")
    data = reg.load()
    findings = reg.validate(data, args.files)
    for level, line in findings:
        print(f"{level}: {line}")
    errors = sum(level == "error" for level, _ in findings)
    print(f"Identifiers {len(reg.entries(data))}, errors {errors}, warnings {len(findings) - errors}")
    if errors:
        sys.exit(1)


def main(argv: list[str] | None = None) -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Registry of methodology rules and their tests")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="repository root (default: current)")
    parser.add_argument("--registry", default=DEFAULT_FILE, help=f"registry file from the root ({DEFAULT_FILE})")
    sub = parser.add_subparsers(dest="command", required=True)

    def command(name: str, func, text: str) -> argparse.ArgumentParser:
        p = sub.add_parser(name, help=text)
        p.set_defaults(func=func)
        return p

    p = command("init", cmd_init, "create the registry with one area")
    p.add_argument("document", nargs="+", help="methodology, path from the root")
    p.add_argument("--area", default="0")
    p.add_argument("--name", help="name of the area (default: name of the root folder)")
    p = command("add", cmd_add, "issue an identifier for a rule, or for a test with --verifies")
    p.add_argument("--area", default="0")
    p.add_argument("--section", required=True, help="heading the rule stands under")
    p.add_argument("--statement", required=True, help="short statement of the rule")
    p.add_argument("--document", type=int, default=0, help="index of the methodology in the area")
    p.add_argument("--verifies", nargs="+", metavar="MI-XNNN")
    p = command("retire", cmd_retire, "retire an identifier; it is never deleted")
    p.add_argument("id")
    p.add_argument("--reason", help="stored as a dated note")
    command("show", cmd_show, "one identifier with its position and tests").add_argument("id")
    p = command("list", cmd_list, "list identifiers")
    p.add_argument("--tests", action="store_true", help="only tests")
    p.add_argument("--untested", action="store_true", help="only active rules without a test")
    command("sync", cmd_sync, "refresh the recorded lines from the methodologies")
    p = command("check", cmd_check, "check the registry against the methodologies")
    p.add_argument("files", nargs="*", type=Path, help="other documents whose citations are checked too")
    args = parser.parse_args(argv)
    try:
        args.func(Registry(args.root, args.registry), args)
    except RegistryError as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
