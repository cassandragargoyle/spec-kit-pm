# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "extract-msg>=0.56.0",
#     "jsonschema>=4.23",
# ]
# ///
"""Keep the correspondence of a project complete: take over new messages, convert them to Markdown.

Methodology: templates/sources/source-register.md, section Correspondence
Contract:    contracts/correspondence-message.schema.json

Originals are never changed and existing conversions never overwritten. The codes are issued
afterwards by source_register.py sync.
"""

from __future__ import annotations

import argparse
import email
import email.policy
import email.utils
import hashlib
import json
import re
import shutil
import sys
from dataclasses import dataclass, field
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path

from common import contract_errors, write_text
from source_register import front_matter

MESSAGES = {".msg", ".eml"}


@dataclass
class Message:
    message_id: str
    sender: str
    to: str
    cc: str
    subject: str
    date: datetime | None
    body: str
    attachments: list[str] = field(default_factory=list)


class _Text(HTMLParser):
    """Readable text of an HTML body for messages without a plain text part"""

    BLOCKS = {"p", "div", "br", "tr", "li", "h1", "h2", "h3", "h4", "table", "blockquote"}
    HIDDEN = {"style", "script", "title"}

    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []
        self.hidden = 0

    def handle_starttag(self, tag: str, attrs: list) -> None:
        self.hidden += tag in self.HIDDEN
        if tag in self.BLOCKS:
            self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        self.hidden -= tag in self.HIDDEN and self.hidden > 0
        if tag in self.BLOCKS:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if not self.hidden:
            self.parts.append(re.sub(r"\s+", " ", data))


def html_text(html: str) -> str:
    parser = _Text()
    parser.feed(html)
    parser.close()
    return "".join(parser.parts)


def tidy(text: object) -> str:
    """One line without control characters"""
    return re.sub(r"[\s\x00-\x1f]+", " ", str(text or "")).strip()


def read_eml(path: Path) -> Message:
    mail = email.message_from_bytes(path.read_bytes(), policy=email.policy.default)
    part = mail.get_body(("plain", "html"))
    body = part.get_content() if part else ""
    if part and part.get_content_subtype() == "html":
        body = html_text(body)
    try:
        sent = email.utils.parsedate_to_datetime(str(mail["date"])) if mail["date"] else None
    except ValueError:
        sent = None
    names = [a.get_filename() or "attached message" for a in mail.iter_attachments()
             if a.get_content_disposition() != "inline"]
    return Message(tidy(mail["message-id"]), tidy(mail["from"]), tidy(mail["to"]), tidy(mail["cc"]),
                   tidy(mail["subject"]), sent, body, [tidy(n) for n in names])


def read_msg(path: Path) -> Message:
    import extract_msg

    with extract_msg.openMsg(path) as mail:
        body = mail.body or ""
        if not body.strip() and getattr(mail, "htmlBody", None):
            html = mail.htmlBody
            body = html_text(html.decode("utf-8", "replace") if isinstance(html, bytes) else html)
        names = [getattr(a, "longFilename", None) or getattr(a, "shortFilename", None) or a.name or "attached message"
                 for a in mail.attachments if not getattr(a, "cid", None) and not getattr(a, "hidden", False)]
        sent = mail.date if isinstance(mail.date, datetime) else None
        return Message(tidy(mail.messageId), tidy(mail.sender), tidy(mail.to), tidy(mail.cc), tidy(mail.subject),
                       sent, body, [tidy(n) for n in names])


def read_message(path: Path) -> Message:
    message = read_msg(path) if path.suffix.lower() == ".msg" else read_eml(path)
    if not (message.sender or message.subject or message.date):
        raise ValueError("not an e-mail message")
    if not message.message_id:
        message.message_id = "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()
    return message


def file_stem(message: Message) -> str:
    """<YYYYMMDDhhmm>-<subject>, safe on every platform"""
    subject = re.sub(r'[<>:"/\\|?*\x00-\x1f]', " ", message.subject)
    subject = re.sub(r"\s+", " ", subject)[:80].strip(" .") or "no subject"
    return f"{message.date:%Y%m%d%H%M}-{subject}" if message.date else f"undated-{subject}"


def to_markdown(message: Message) -> str:
    """Conversion whose front matter follows the contract; JSON values are valid YAML"""
    fields = {"message_id": message.message_id, "from": message.sender, "to": message.to, "cc": message.cc,
              "subject": message.subject, "date": message.date.isoformat() if message.date else None,
              "attachments": message.attachments}
    errors = contract_errors(fields, "correspondence-message.schema.json")
    if errors:
        raise ValueError("; ".join(errors))
    body = message.body.replace("\r\n", "\n").replace("\r", "\n").replace("\xa0", " ").replace("\x00", "")
    body = re.sub(r"\n{3,}", "\n\n", "\n".join(line.rstrip() for line in body.split("\n"))).strip()
    head = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fields.items())
    return f"---\n{head}\n---\n\n# {message.subject or '(no subject)'}\n\n{body}\n"


def messages_in(folder: Path) -> list[Path]:
    return sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in MESSAGES)


def stored_ids(folder: Path) -> tuple[set[str], list[str]]:
    """Identities of the messages already kept in the project"""
    ids, problems = set(), []
    for path in messages_in(folder):
        note = path.with_suffix(".md")
        known = front_matter(note).get("message_id") if note.is_file() else None
        try:
            ids.add(known or read_message(path).message_id)
        except Exception as error:  # a damaged message must not stop the others
            problems.append(f"{path.name}: {error}")
    return ids, problems


def take_over(source: Path, folder: Path, check: bool) -> tuple[list[str], list[str]]:
    """Copy messages the project does not have yet"""
    done: list[str] = []
    ids, problems = stored_ids(folder) if folder.is_dir() else (set(), [])
    # any file of the same stem would be taken for a conversion of the new message
    stems = {p.stem.lower() for p in folder.iterdir()} if folder.is_dir() else set()
    for path in messages_in(source):
        try:
            message = read_message(path)
        except Exception as error:
            problems.append(f"{path.name}: {error}")
            continue
        if message.message_id in ids:
            continue
        ids.add(message.message_id)
        stem = name = file_stem(message)
        number = 1
        while name.lower() in stems:
            number += 1
            name = f"{stem}-{number}"
        stems.add(name.lower())
        target = f"{name}{path.suffix.lower()}"
        if not check:
            folder.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, folder / target)
        done.append(target)
    return done, problems


def convert(folder: Path, check: bool) -> tuple[list[str], list[str]]:
    """Write the missing Markdown conversions"""
    done, problems = [], []
    for path in messages_in(folder):
        note = path.with_name(path.stem + ".md")
        if note.exists():
            continue
        try:
            text = to_markdown(read_message(path))
        except Exception as error:
            problems.append(f"{path.name}: {error}")
            continue
        if not check:
            write_text(note, text)
        done.append(note.name)
    return done, problems


def main(argv: list[str] | None = None) -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Take over new e-mails and convert them to Markdown")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="artifact directory (default: current)")
    parser.add_argument("--folder", default="correspondence", help="folder of the messages from the root")
    parser.add_argument("--from", dest="source", type=Path, help="folder with exported .msg / .eml files, only read")
    parser.add_argument("--check", action="store_true", help="write nothing; exit 1 when something is missing")
    args = parser.parse_args(argv)

    folder = (args.root / args.folder).resolve()
    if args.source and not args.source.is_dir():
        sys.exit(f"error: not a directory: {args.source}")
    if not args.source and not folder.is_dir():
        sys.exit(f"error: not a directory: {folder}")

    taken, problems = take_over(args.source, folder, args.check) if args.source else ([], [])
    converted, failed = convert(folder, args.check) if folder.is_dir() else ([], [])
    problems = list(dict.fromkeys(problems + failed))
    for verb, names in (("new", taken), ("to convert" if args.check else "converted", converted)):
        for name in names:
            print(f"{verb}: {name}")
    for problem in problems:
        print(f"error: {problem}")
    print(f"New {len(taken)}, conversions {len(converted)}, errors {len(problems)}")
    if problems or (args.check and (taken or converted)):
        sys.exit(1)


if __name__ == "__main__":
    main()
