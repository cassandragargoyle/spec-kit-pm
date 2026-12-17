# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "jsonschema>=4.23",
# ]
# ///
"""Source register of a project: permanent codes for the documents other records cite.

Methodology: templates/sources/source-register.md
Contract:    contracts/source-register.schema.json

Other tools can import the module:

    from source_register import Register
    code = Register(project_root).resolve("correspondence/202601010900-Offer.msg")
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Iterator
from datetime import date
from pathlib import Path, PurePosixPath

from common import contract_errors, contract_id, write_text

CONTRACT = "source-register.schema.json"
DEFAULT_FILE = "sources/sources.json"
VALIDITY = ("active", "legacy")
DOCUMENTS = {".md", ".msg", ".eml", ".pdf", ".docx", ".pptx", ".xlsx", ".odt", ".ods", ".odp",
             ".json", ".csv", ".txt", ".html", ".zip", ".png", ".jpg"}
PICTURES = {".png", ".jpg"}

SETTINGS = {
    "codeWidth": 3,
    "types": [
        {"prefix": "S-J", "title": "Meetings", "paths": ["meetings/*-minutes.*"], "discover": True,
         "label": "sequence", "labelText": "Project meeting"},
        {"prefix": "S-R", "title": "Research and external sources", "paths": ["documents/research/**"],
         "discover": True},
        {"prefix": "S-D", "title": "Documents handed over", "paths": ["documents/**"], "discover": True},
        {"prefix": "S-K", "title": "Correspondence", "paths": ["correspondence/*"], "discover": True,
         "label": "party", "labelText": "E-mail"},
        {"prefix": "S-P", "title": "Working material", "internal": True},
    ],
    "ignore": ["**/README.md", "**/INDEX.md", "**/~$*", "**/.*"],
    "records": [{"glob": "decisions.md"}],
    "people": {},
    "ownDomains": [],
    "ownPeople": [],
    "legacyPaths": ["documents/legacy/**"],
    "internalPaths": ["documents/legacy/**"],
    "internalWhen": [{"field": "confidential", "value": "true"}, {"field": "visibility", "value": "internal"}],
    "restricted": [],
    "forbiddenInLabels": [],
    "wording": {},
}

WORDING = {
    "detailed": "Source register — detailed",
    "detailedIntro": "Internal. Generated from `sources.json`, do not edit.",
    "brief": "Source register — brief",
    "briefIntro": "Generated from `sources.json`, do not edit. Internal sources are left out.",
    "code": "Code", "date": "Date", "party": "Party", "title": "Title", "file": "File", "flags": "Flags",
    "usedBy": "Used by", "label": "Label", "legacy": "legacy", "internal": "internal", "own": "our own",
    "unextracted": "not extracted", "undated": "undated", "unknownParty": "unknown sender",
}


class RegisterError(Exception):
    """A request the register has to refuse; the message is meant for the user"""


def front_matter(path: Path) -> dict[str, str]:
    """Scalar front matter values; enough for the fields the register needs"""
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    match = re.match(r"---\r?\n(.*?)\r?\n---\s*(?:\n|$)", text, re.S)
    out = {}
    for key, value in re.findall(r"^([A-Za-z_][\w-]*):[ \t]*(.*?)[ \t\r]*$", match[1] if match else "", re.M):
        if value.startswith('"'):
            try:
                value = str(json.loads(value))
            except ValueError:
                value = value.strip('"')
        out[key] = "" if value == "null" else value.strip("'")
    return out


def person(name: str) -> str:
    """Turn 'Doe, Jane' and 'Dr. Jane Doe <jane@acme.example>' into 'Jane Doe'"""
    name = re.sub(r"\s*[<(].*", "", name.strip()).strip("\"' ")
    if re.fullmatch(r"[^\W\d]+[,;] [^\W\d]+", name):
        name = " ".join(reversed(re.split(r"[,;] ", name)))
    return re.sub(r"^(?:[A-Z][A-Za-z]{1,5}\. )+|,.*$", "", name).strip()


def date_in(text: str) -> str | None:
    """Date at the start of a file or folder name, the innermost one first"""
    for part in reversed(PurePosixPath(text).parts):
        match = re.match(r"(\d{4})-?(\d{2})-?(\d{2})", part)
        if match:
            try:
                return date(*map(int, match.groups())).isoformat()
            except ValueError:
                continue
    return None


def matches(ref: str, globs: list[str]) -> bool:
    return any(PurePosixPath(ref).full_match(glob) for glob in globs)


class Register:
    """Register of one project; every public call reads the current file"""

    def __init__(self, root: Path | str, file: Path | str = DEFAULT_FILE) -> None:
        self.root = Path(root).resolve()
        self.file = (self.root / file).resolve()

    # ---------------------------------------------------------------- data

    def load(self) -> dict:
        """Register with defaults filled in"""
        if not self.file.is_file():
            raise RegisterError(f"{self.file} does not exist, run init first")
        try:
            data = json.loads(self.file.read_text(encoding="utf-8"))
        except ValueError as error:
            raise RegisterError(f"{self.file} is not valid JSON: {error}") from error
        errors = contract_errors(data, CONTRACT)
        if errors:
            raise RegisterError(f"{self.file} breaks the contract:\n  " + "\n  ".join(errors))
        data["settings"] = {**SETTINGS, **data["settings"]}
        prefixes = [t["prefix"] for t in data["settings"]["types"]]
        for source in data["sources"]:
            if self.prefix(source["code"]) not in prefixes:
                raise RegisterError(f"{source['code']}: its type is missing in settings.types")
        return data

    def save(self, data: dict) -> None:
        order = [t["prefix"] for t in data["settings"]["types"]]
        data["updated"] = date.today().isoformat()
        data["sources"].sort(key=lambda s: (order.index(self.prefix(s["code"])), self.number(s["code"])))
        errors = contract_errors(data, CONTRACT)
        if errors:
            raise RegisterError("refusing to save, the contract would be broken:\n  " + "\n  ".join(errors))
        write_text(self.file, json.dumps(data, ensure_ascii=False, indent=2) + "\n")

    @staticmethod
    def prefix(code: str) -> str:
        return code.rpartition("-")[0]

    @staticmethod
    def number(code: str) -> int:
        return int(code.rpartition("-")[2])

    @staticmethod
    def code_pattern(settings: dict) -> re.Pattern[str]:
        prefixes = "|".join(re.escape(t["prefix"]) for t in settings["types"])
        return re.compile(rf"(?<![\w-])(?:{prefixes})-\d{{2,}}(?![\w-])")

    # --------------------------------------------------------------- paths

    def clean(self, ref: str) -> str:
        """Path from the project root with forward slashes"""
        ref = str(ref).strip().replace("\\", "/")
        if Path(ref).is_absolute():
            try:
                return Path(ref).resolve().relative_to(self.root).as_posix()
            except ValueError:
                return ref
        return ref.removeprefix("./")

    def key(self, ref: str) -> str:
        """An original and its conversion are one source, so the suffix does not count"""
        path = PurePosixPath(self.clean(ref))
        return str(path.with_suffix("")) if path.suffix.lower() in DOCUMENTS else str(path)

    def is_path(self, ref: str) -> bool:
        """A reference to a file, as opposed to a description in words"""
        ref = self.clean(ref)
        return "\n" not in ref and PurePosixPath(ref).suffix.lower() in DOCUMENTS

    def files_of(self, ref: str) -> list[str]:
        """The document and its conversions that exist on disk"""
        ref = self.clean(ref)
        folder = (self.root / ref).parent
        if not self.is_path(ref) or not folder.is_dir():
            return []
        parent, key = PurePosixPath(ref).parent, self.key(ref)
        names = ((parent / f.name).as_posix() for f in folder.iterdir()
                 if f.is_file() and f.suffix.lower() in DOCUMENTS)
        return sorted(name for name in names if self.key(name) == key)

    def type_of(self, ref: str, settings: dict) -> dict:
        ref = self.clean(ref)
        found = next((t for t in settings["types"] if not t.get("paths") or matches(ref, t["paths"])), None)
        if not found:
            raise RegisterError(f"no type in settings.types covers {ref}")
        return found

    def restricted(self, ref: str, settings: dict) -> str | None:
        """Reason why the project does not allow the document to be registered"""
        ref = self.clean(ref)
        folder = (self.root / ref).parent
        if not settings["restricted"] or not folder.is_dir():
            return None
        same = {self.root / f for f in self.files_of(ref) if f.endswith(".md")}
        whole = any(matches(ref, rule.get("wholeFolderIn", [])) for rule in settings["restricted"])
        for note in sorted(folder.glob("*.md") if whole else same):
            fields = front_matter(note)
            for rule in settings["restricted"]:
                applies = note in same or matches(ref, rule.get("wholeFolderIn", []))
                if applies and fields.get(rule["field"], "").lower() == rule["value"].lower():
                    return rule["reason"]
        return None

    # --------------------------------------------------------- description

    def describe(self, ref: str, settings: dict) -> dict:
        """Everything that can be read from the files"""
        ref, files = self.clean(ref), self.files_of(ref)
        texts = [f for f in files if f.endswith(".md")]
        originals = [f for f in files if f not in texts]
        path = (originals or texts)[0]
        fields, heading = {}, ""
        if texts:
            fields = front_matter(self.root / texts[0])
            found = re.search(r"^# (.+)$", (self.root / texts[0]).read_text(encoding="utf-8", errors="replace"), re.M)
            heading = found[1].strip() if found else ""
        address = re.search(r"[\w.+-]+@[\w.-]+", fields.get("from", ""))
        address = address[0].lower() if address else ""
        party = settings["people"].get(address) or person(fields.get("from", "")) or address
        stem = re.sub(r"^(?:\d{12}|\d{8}|\d{4}-\d{2}-\d{2})-", "", PurePosixPath(path).stem)
        title = fields.get("subject") or fields.get("title") or heading or stem
        internal = (self.type_of(ref, settings).get("internal", False)
                    or any(matches(f, settings["internalPaths"]) for f in files)
                    or any(fields.get(c["field"], "").lower() == c["value"].lower() for c in settings["internalWhen"]))
        own = address.rpartition("@")[2] in settings["ownDomains"] or party in settings["ownPeople"]
        return {"date": date_in(ref) or date_in(fields.get("date", "")), "title": re.sub(r"\s+", " ", title).strip(),
                "party": party, "own": own, "path": path, "files": files, "internal": internal,
                "extracted": bool(texts)}

    def label(self, source: dict, data: dict) -> str:
        """Neutral label: no date, file name or subject of an e-mail"""
        settings, taken = data["settings"], {s["label"] for s in data["sources"]}
        kind = next(t for t in settings["types"] if t["prefix"] == self.prefix(source["code"]))
        style, opening = kind.get("label", "title"), kind.get("labelText", kind["title"])
        if style == "title":
            text = re.sub(r"\d{1,2}\. ?\d{1,2}\. ?\d{4}|\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{4}", "", source["title"])
            text = re.sub(r"\(\s*\)", "", text.replace("_", " "))
            base = re.sub(r"\s+", " ", text).strip(" -—,") or kind["title"]
            if base not in taken:
                return base
        else:
            words = {**WORDING, **settings["wording"]}
            base = opening if style == "sequence" else f"{opening} — {source['party'] or words['unknownParty']}"
        number = 2 if style == "title" else 1
        while f"{base} {number}" in taken:
            number += 1
        return f"{base} {number}"

    # --------------------------------------------- interface for other tools

    def index(self) -> dict[str, dict]:
        return {s["code"]: s for s in self.load()["sources"]}

    def find(self, ref: str, data: dict) -> dict | None:
        """Source by its code or by the path of any of its files"""
        code, key = self.clean(ref).upper(), self.key(ref)
        return next((s for s in data["sources"] if s["code"] == code or self.key(s["path"]) == key), None)

    def register(self, ref: str, data: dict) -> dict:
        """Add a document under the next free code; the caller saves the data"""
        settings = data["settings"]
        if not self.files_of(ref):
            raise RegisterError(f"source does not exist: {ref}")
        reason = self.restricted(ref, settings)
        if reason:
            raise RegisterError(f"{self.clean(ref)} must not be registered: {reason}")
        prefix = self.type_of(ref, settings)["prefix"]
        number = max((self.number(s["code"]) for s in data["sources"] if self.prefix(s["code"]) == prefix), default=0)
        source = {"code": f"{prefix}-{number + 1:0{settings['codeWidth']}d}", **self.describe(ref, settings),
                  "label": "", "validity": "legacy" if matches(self.clean(ref), settings["legacyPaths"]) else "active",
                  "note": "", "registeredAt": date.today().isoformat()}
        source["label"] = self.label(source, data)
        data["sources"].append(source)
        return source

    def resolve(self, ref: str) -> str:
        """Code to store: a code is verified, a path translated, a description left as it is"""
        data = self.load()
        source = self.find(ref, data)
        if source:
            return source["code"]
        if self.code_pattern(data["settings"]).fullmatch(ref.strip().upper()):
            raise RegisterError(f"unknown code {ref}")
        if not self.is_path(ref):
            return ref
        source = self.register(ref, data)
        self.save(data)
        return source["code"]

    # --------------------------------------------------------------- usage

    def references(self, data: dict) -> Iterator[tuple[str, str]]:
        """Pairs (code or path, record that holds it) from the files in settings.records"""
        pattern = self.code_pattern(data["settings"])
        known = {self.key(s["path"]) for s in data["sources"]}

        def walk(node: object, user: str, id_field: str) -> Iterator[tuple[str, str]]:
            if isinstance(node, dict):
                own_id = node.get(id_field)
                user = str(own_id) if isinstance(own_id, (str, int)) else user
                for value in node.values():
                    yield from walk(value, user, id_field)
            elif isinstance(node, list):
                for value in node:
                    yield from walk(value, user, id_field)
            elif isinstance(node, str):
                yield from ((code, user) for code in pattern.findall(node))
                if self.is_path(node) and self.key(node) in known:
                    yield node, user

        for record in data["settings"]["records"]:
            for path in sorted(self.root.glob(record["glob"])):
                if not path.is_file() or path.parent == self.file.parent:
                    continue
                name, text = path.relative_to(self.root).as_posix(), path.read_text(encoding="utf-8")
                if path.suffix.lower() == ".json":
                    try:
                        yield from walk(json.loads(text), name, record.get("idField", "id"))
                    except ValueError as error:
                        raise RegisterError(f"{name} is not valid JSON: {error}") from error
                else:
                    yield from ((code, name) for code in pattern.findall(text))

    def usage(self, data: dict) -> dict[str, list[str]]:
        """Records citing each source"""
        used: dict[str, list[str]] = {s["code"]: [] for s in data["sources"]}
        for ref, user in self.references(data):
            source = self.find(ref, data)
            if source and user not in used[source["code"]]:
                used[source["code"]].append(user)
        return used

    def inventory(self, settings: dict) -> list[str]:
        """Documents of the types that are registered without being cited, oldest first"""
        found: dict[str, str] = {}
        for kind in settings["types"]:
            for glob in kind.get("paths", []) if kind.get("discover") else []:
                for path in sorted(self.root.glob(glob)):
                    ref = path.relative_to(self.root).as_posix()
                    if (path.is_file() and path.suffix.lower() in DOCUMENTS - PICTURES
                            and not matches(ref, settings["ignore"]) and self.file.parent not in path.parents
                            and self.type_of(ref, settings) is kind):
                        found.setdefault(self.key(ref), ref)
        return sorted(found.values(), key=lambda r: (date_in(r) or "9999", r))

    # --------------------------------------------------------------- tasks

    def sync(self) -> tuple[list[dict], list[str]]:
        """Register new documents and refresh what can change later; returns new and skipped ones"""
        data = self.load()
        settings, added, skipped = data["settings"], [], []
        for source in data["sources"]:
            if self.files_of(source["path"]):
                fresh = self.describe(source["path"], settings)
                source.update(files=fresh["files"], extracted=fresh["extracted"], own=source["own"] or fresh["own"],
                              internal=source["internal"] or fresh["internal"],
                              party=source["party"] or fresh["party"], date=source["date"] or fresh["date"])
        known = {self.key(s["path"]) for s in data["sources"]}
        for ref in self.inventory(settings):
            if self.key(ref) in known:
                continue
            reason = self.restricted(ref, settings)
            if reason:
                skipped.append(f"{ref} ({reason})")
            else:
                added.append(self.register(ref, data))
        self.save(data)
        self.write_views(data)
        return added, skipped

    def validate(self, data: dict) -> list[tuple[str, str]]:
        """Findings as (error | warning, text)"""
        out: list[tuple[str, str]] = []
        settings, codes = data["settings"], [s["code"] for s in data["sources"]]
        keys = [self.key(s["path"]) for s in data["sources"]]
        for dup in sorted({x for group in (codes, keys) for x in group if group.count(x) > 1}):
            out.append(("error", f"{dup} is registered twice"))
        for source in data["sources"]:
            code = source["code"]
            if not (self.root / source["path"]).is_file():
                out.append(("error", f"{code}: file is missing: {source['path']} (moved? set {code} --path <new>)"))
                continue
            reason = self.restricted(source["path"], settings)
            if reason:
                out.append(("error", f"{code} must not be registered: {reason}"))
            for pattern in [] if source["internal"] else settings["forbiddenInLabels"]:
                if re.search(pattern, source["label"], re.I):
                    out.append(("error", f"{code}: label matches forbidden '{pattern}'"))
        for ref, user in dict.fromkeys(self.references(data)):
            if self.is_path(ref):
                out.append(("warning", f"{user}: source stored as a path instead of a code: {ref}"))
            elif ref not in codes:
                out.append(("error", f"{user}: unknown source code {ref}"))
        for ref in self.inventory(settings):
            if self.key(ref) not in keys and not self.restricted(ref, settings):
                out.append(("warning", f"document is not registered (run sync): {ref}"))
        return out

    # --------------------------------------------------------------- views

    def flags(self, source: dict, words: dict) -> str:
        on = {"legacy": source["validity"] == "legacy", "internal": source["internal"], "own": source["own"],
              "unextracted": not source["extracted"]}
        return ", ".join(words[name] for name, is_on in on.items() if is_on)

    def write_views(self, data: dict) -> None:
        words, used = {**WORDING, **data["settings"]["wording"]}, self.usage(data)

        def table(title: str, columns: list[str], rows: list[list[str]]) -> list[str]:
            if not rows:
                return []
            heads = [words[c] for c in columns]
            cells = [[(c or "—").replace("|", "\\|") for c in row] for row in rows]
            return ["", f"## {title}", "", f"| {' | '.join(heads)} |",
                    f"| {' | '.join('-' * max(3, len(h)) for h in heads)} |",
                    *(f"| {' | '.join(row)} |" for row in cells)]

        def plain(text: str) -> str:
            return re.sub(r"([*_<\[`])", r"\\\1", text)

        detailed = [f"# {words['detailed']}", "", words["detailedIntro"]]
        brief = [f"# {words['brief']}", "", words["briefIntro"]]
        for kind in data["settings"]["types"]:
            group = [s for s in data["sources"] if self.prefix(s["code"]) == kind["prefix"]]
            detailed += table(kind["title"], ["code", "date", "party", "title", "file", "flags", "usedBy"], [
                [f"`{s['code']}`", s["date"] or words["undated"], plain(s["party"]),
                 plain(s["title"] + (f" ({s['note']})" if s["note"] else "")), f"`{s['path']}`",
                 self.flags(s, words), plain(", ".join(used[s["code"]]))] for s in group])
            brief += table(kind["title"], ["code", "label"],
                           [[f"`{s['code']}`", plain(s["label"])] for s in group if not s["internal"]])
        for name, lines in (("sources-detailed.md", detailed), ("sources-brief.md", brief)):
            write_text(self.file.with_name(name), "\n".join(lines) + "\n")


# ------------------------------------------------------------------ commands

def print_source(reg: Register, source: dict, data: dict) -> None:
    print(f"{source['code']}  {source['date'] or 'undated'}  {source['party'] or '—'} — {source['title']}")
    print(f"  label: {source['label']}\n  flags: {reg.flags(source, WORDING) or '—'}")
    for name in source["files"]:
        print(f"  file: {name}")
    if source["note"]:
        print(f"  note: {source['note']}")
    print(f"  used by: {', '.join(reg.usage(data)[source['code']]) or '—'}")


def cmd_init(reg: Register, args: argparse.Namespace) -> None:
    if reg.file.exists():
        raise RegisterError(f"{reg.file} already exists")
    reg.save({"$schema": contract_id(CONTRACT), "version": 1, "project": args.project or reg.root.name, "updated": "",
              "settings": SETTINGS, "sources": []})
    print(f"Created {reg.file}\nReview its settings before the first sync, issued codes are permanent")


def cmd_sync(reg: Register, args: argparse.Namespace) -> None:
    added, skipped = reg.sync()
    for source in added:
        print(f"{source['code']}  {source['path']}")
    for entry in skipped:
        print(f"skipped: {entry}")
    print(f"New {len(added)}, skipped {len(skipped)}, total {len(reg.index())}")


def cmd_list(reg: Register, args: argparse.Namespace) -> None:
    data = reg.load()
    used = reg.usage(data)
    for s in data["sources"]:
        if (args.type and reg.prefix(s["code"]) != args.type.upper()) or (args.unused and used[s["code"]]):
            continue
        print(f"{s['code']}  {s['date'] or '—':<10}  {len(used[s['code']]):>2}×  {s['party'] or '—'} — {s['title']}")


def cmd_show(reg: Register, args: argparse.Namespace) -> None:
    data = reg.load()
    source = reg.find(args.ref, data)
    if not source:
        raise RegisterError(f"{args.ref} is not registered")
    print_source(reg, source, data)


def cmd_add(reg: Register, args: argparse.Namespace) -> None:
    if not reg.is_path(args.path):
        raise RegisterError(f"not a path to a supported document: {args.path}")
    code = reg.resolve(args.path)
    data = reg.load()
    reg.write_views(data)
    print_source(reg, reg.find(code, data), data)


def cmd_set(reg: Register, args: argparse.Namespace) -> None:
    data = reg.load()
    source = reg.find(args.code, data)
    if not source:
        raise RegisterError(f"unknown code {args.code}")
    if args.path:
        if not reg.files_of(args.path):
            raise RegisterError(f"source does not exist: {args.path}")
        if reason := reg.restricted(args.path, data["settings"]):
            raise RegisterError(f"{args.path} must not be registered: {reason}")
        other = reg.find(args.path, data)
        if other and other is not source:
            raise RegisterError(f"{args.path} is already registered as {other['code']}")
        fresh = reg.describe(args.path, data["settings"])
        source.update({f: fresh[f] for f in ("path", "files", "extracted")})
    for name in ("label", "note", "title", "party", "validity"):
        if getattr(args, name) is not None:
            source[name] = getattr(args, name)
    if args.internal:
        source["internal"] = args.internal == "yes"
    reg.save(data)
    reg.write_views(data)
    print_source(reg, source, data)


def cmd_check(reg: Register, args: argparse.Namespace) -> None:
    data = reg.load()
    findings = reg.validate(data)
    for level, line in findings:
        print(f"{level}: {line}")
    errors = sum(level == "error" for level, _ in findings)
    print(f"Sources {len(data['sources'])}, errors {errors}, warnings {len(findings) - errors}")
    if errors:
        sys.exit(1)


def cmd_views(reg: Register, args: argparse.Namespace) -> None:
    reg.write_views(reg.load())


def main(argv: list[str] | None = None) -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Source register of a project")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="artifact directory (default: current)")
    parser.add_argument("--register", default=DEFAULT_FILE, help=f"register file from the root ({DEFAULT_FILE})")
    sub = parser.add_subparsers(dest="command", required=True)

    def command(name: str, func, text: str) -> argparse.ArgumentParser:
        p = sub.add_parser(name, help=text)
        p.set_defaults(func=func)
        return p

    command("init", cmd_init, "create the register").add_argument("--project", help="project_id of the Charter")
    command("sync", cmd_sync, "register new documents and regenerate both views")
    p = command("list", cmd_list, "list sources")
    p.add_argument("--type", help="prefix, e.g. S-K")
    p.add_argument("--unused", action="store_true", help="only sources nothing refers to")
    command("show", cmd_show, "one source and everything that uses it").add_argument("ref", help="code or path")
    command("add", cmd_add, "register one document").add_argument("path")
    p = command("set", cmd_set, "edit a source; the code never changes")
    p.add_argument("code")
    for name in ("--label", "--note", "--title", "--party", "--path"):
        p.add_argument(name)
    p.add_argument("--validity", choices=VALIDITY)
    p.add_argument("--internal", choices=("yes", "no"), help="internal sources are left out of the brief view")
    command("check", cmd_check, "check the register and references to it")
    command("views", cmd_views, "regenerate both views")
    args = parser.parse_args(argv)
    try:
        args.func(Register(args.root, args.register), args)
    except RegisterError as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
