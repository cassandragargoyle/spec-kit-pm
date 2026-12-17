# Instruction Registry — Specification & Template

## Convention

A methodology is useful in a review only if one exact rule can be cited, and the citation
must survive a rewrite of the methodology. Section numbers and headings do not: they move.
Each binding rule therefore gets a **permanent identifier**, issued by a registry.

| Identifier | Meaning | Example |
| ---------- | ------- | ------- |
| `MI-XNNN` | Methodological Instruction: one binding rule | `MI-0003` |
| `MI-T-XNNN` | Methodological Instruction Test: a check that a rule is followed | `MI-T-0001` |

`X` is the **area**, a digit or a capital letter; `NNN` is the number within it. Areas number
independently, e.g. one for the organisation's baseline and one for a project's own rules.

The registry is one JSON file per repository, by default `docs/contributing/MI-REGISTRY.json`.
It serves all projects of that repository. Its structure is fixed by the contract
[`instruction-registry.schema.json`](../../contracts/instruction-registry.schema.json).

## Rules

1. **An identifier is permanent.** It is never renumbered and never reused.
2. **The registry issues the number** from `next_free` of the area. A gap is never filled.
3. **`MI` and `MI-T` are separate series.** `MI-0007` and `MI-T-0007` are unrelated.
4. **Only a normative statement is numbered.** Rationale, examples, and considered options
   are not. Neither are tasks, decisions, and review comments; they have their own records.
5. **A test names the rules it verifies.** A rule without a test is allowed, a test without
   a rule is not.
6. **The methodology owns the wording**, the registry owns the numbering. The registry holds
   only a short statement and the position.
7. **A retired rule keeps its entry**, with `status: retired`, so older citations still
   resolve. Its identifier is removed from the methodology.
8. **The registry and the methodology change together**, in one commit. Where they live in
   different repositories, commit both at the same time.
9. **The number says nothing about position.** The position is in `section` and `line`.

## Using Identifiers

- **Author** writes the identifier next to the rule: `**MI-0003** Name the actor of every step.`
- **Reviewer** cites the identifier in each finding, e.g. "chapter 2 breaks `MI-0003`", and
  goes through the tests as a checklist.
- **AI agent** looks up one identifier in the registry instead of loading the whole
  methodology, and opens the methodology when it needs the full wording.

## Procedures

### Add a rule

1. Take the number from `next_free` of the area and raise it.
2. Add the entry to `instructions`, or to `tests` with `verifies` filled in, and update `counts`.
3. Write the identifier next to the rule in the methodology.
4. Record the line, check the registry, and commit both files.

### Retire a rule

1. Set `status` to `retired`.
2. Remove the rule from the methodology.
3. Retire the tests that verified only this rule, or point them at its replacement.
4. For a larger change, add a dated reason to `notes`.

## Template

```json
{
  "version": 1,
  "title": "Methodological instruction registry",
  "updated": "<YYYY-MM-DD>",
  "areas": {
    "0": {
      "name": "<Repository or organisation>",
      "documents": ["docs/contributing/<METHODOLOGY>.md"],
      "next_free": { "MI": 2, "MI-T": 2 },
      "counts": { "MI": 1, "MI-T": 1 },
      "instructions": [
        { "id": "MI-0001", "section": "<Heading>", "statement": "<Name the actor of every step>", "line": 12 }
      ],
      "tests": [
        { "id": "MI-T-0001", "section": "<Heading>", "statement": "<No step has an unnamed actor>", "line": 30, "verifies": ["MI-0001"] }
      ]
    }
  }
}
```

## Reference Script

Optional; see [`scripts/README.md`](../../scripts/README.md).

## References

- Contracts: [`contracts/README.md`](../../contracts/README.md)
- Evidence for project statements, which is a different register:
  [`templates/sources/source-register.md`](../sources/source-register.md)
