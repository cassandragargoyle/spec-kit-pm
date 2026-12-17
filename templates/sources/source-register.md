# Source Register — Specification & Template

## Convention

Every statement and decision in a project should be traceable to the document it stands on.
A decision log records **what was decided, by whom, and why**; the source register records
**which document it is based on**.

Describing a source in prose carries names, dates, and file names into the text, and a file
path breaks when the file moves. The register replaces both with a **permanent code**: the
text holds the code, the register holds the details.

The register is one JSON file, `sources/sources.json` in the project's `artifact_directory`.
Its structure is fixed by the contract
[`source-register.schema.json`](../../contracts/source-register.schema.json).

## Source Types

| Prefix | Source | Default location |
| ------ | ------ | ---------------- |
| `S-J` | Meeting, interview, or call; its record is the minutes | `meetings/*-minutes.*` |
| `S-R` | Research and external sources | `documents/research/` |
| `S-D` | Document handed over by another party | `documents/` |
| `S-K` | Correspondence | `correspondence/` |
| `S-P` | Working material and own outputs | anything else |

A code is the prefix and a number, e.g. `S-K-055`. Prefixes, titles, and locations are
defaults; an adopting org MAY replace them in `settings.types`.

## Two Views

| View | Content | Audience |
| ---- | ------- | -------- |
| Detailed | Code, date, party, title, file, flags, where it is used | Internal only |
| Brief | Code and a neutral label; internal sources are left out | MAY leave the organisation |

Both are generated from the register and never edited by hand.

## Rules

1. **Every cited source has a code.** A source without a code is not cited.
2. **A code is permanent.** It is never changed or reused; an entry is never deleted.
3. **The register issues the code.** Nobody picks a number by hand.
4. **Numbers do not carry chronology.** A source found later takes the next free number.
5. **Only the brief view leaves the organisation**, reduced to the codes the document uses.
6. **A brief label is neutral**: no date, file name, or e-mail subject.
7. **In a document the reference is a footnote**, e.g. `[^S-D-10]`.
8. **A code does not replace stating the basis.** The sentence still says what it stands on.
9. **Every source has a validity**: `active` or `legacy`.
10. **An original and its text conversion are one source** with one code.
11. **A source that has not been read into text is registered too**, and marked so.
12. **Data files store the code, not the path.** Tools MAY accept a path and translate it.
13. **One register per project.** Other records refer to it and keep no numbering of their own.
14. **Our own text is not evidence.** A sent e-mail is marked as our own; a fact needs
    a document created outside the team. Agreed minutes count as evidence.
15. **Restricted documents are not registered.** The project lists the conditions in
    `settings.restricted`.
16. **A decision without a document is described in words** and gets a code once written down.
17. **Our own output becomes a source only when something refers to it.** E-mails and minutes
    are the exception: they record the project's communication and are registered at once.

## Correspondence

1. The original message (`.msg` or `.eml`) is kept unchanged in `correspondence/`.
2. Its name is `<YYYYMMDDhhmm>-<subject>`, with the time stated by the message.
3. A Markdown conversion of the same name lies next to it, with front matter defined by
   [`correspondence-message.schema.json`](../../contracts/correspondence-message.schema.json).
4. One message is stored once; its identity is `message_id`, not the file name.
5. An existing conversion is never overwritten, since it may hold manual corrections.

## Linking with Decisions

Each entry of `decisions.md` names its sources by code in the field *Basis* — see the
[decision log](../decisions/decision-log.md). List the files that hold
references in `settings.records`, so the register can show where a source is used and report
unknown codes.

## Template

```json
{
  "version": 1,
  "project": "<project-id>",
  "updated": "<YYYY-MM-DD>",
  "settings": {
    "ownDomains": ["<our-domain.example>"],
    "records": [{ "glob": "decisions.md" }]
  },
  "sources": [
    {
      "code": "S-K-001",
      "date": "<YYYY-MM-DD>",
      "title": "<Subject>",
      "party": "<Sender>",
      "own": false,
      "path": "correspondence/<YYYYMMDDhhmm>-<subject>.msg",
      "files": ["correspondence/<YYYYMMDDhhmm>-<subject>.msg"],
      "internal": false,
      "extracted": false,
      "label": "E-mail — <Sender> 1",
      "validity": "active",
      "note": "",
      "registeredAt": "<YYYY-MM-DD>"
    }
  ]
}
```

## Reference Scripts

Optional; see [`scripts/README.md`](../../scripts/README.md).

## References

- Contracts: [`contracts/README.md`](../../contracts/README.md)
- Charter and `artifact_directory`: [`templates/project/charter.md`](../project/charter.md)
