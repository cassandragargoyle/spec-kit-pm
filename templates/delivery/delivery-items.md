# Delivery Items — Specification & Template

## Convention

Delivery projects track their scope as a **delivery-item list** — one row
per deliverable, consolidated from the source documentation (contract,
specification, budget). The list lives in the project's
`artifact_directory` (e.g. `scope/delivery-items.md`) and cites the
Charter's `project_id`.

Each item carries a **lifecycle state**. The state answers the question a
status meeting would ask: where is this deliverable between idea and money
in the bank?

## Item Lifecycle States

| State | Meaning | Required evidence |
| ------------- | ------------------------------------------------------------ | -------------------------------------------- |
| `concept` | Described in source documentation only; not budgeted or committed | Reference to the source document section |
| `planned` | Committed in a budget / order; phase or date assigned | Budget or order line |
| `in-progress` | Work has started | — |
| `delivered` | Handed over to the client for acceptance | Sub-acceptance protocol in `execution/` |
| `accepted` | Client confirmed acceptance | Acceptance report in `validation/` |
| `invoiced` | Invoice issued for the item (or the stage containing it) | Invoice reference; ERP is the source of truth |
| `paid` | Payment received | Per ERP |

## Rules

1. States advance monotonically in the order above. Deviations (e.g.
   advance invoicing before acceptance) are allowed but MUST be recorded
   in the project's decision log.
2. `accepted` MUST reference an acceptance artifact in `validation/`;
   `delivered` SHOULD reference a protocol in `execution/`.
3. Financial states (`invoiced`, `paid`) are **mirrors, not masters**: the
   adopting org's ERP / accounting system is authoritative. The item list
   carries only the state and a document reference — never amounts due or
   payment details.
4. Adopting orgs MAY rename the states in their display language (org
   profile); the semantics and order MUST stay.

## Template

```markdown
| # | Delivery item | Location / chapter | Phase | State | Note | Source reference |
| ----- | ------------- | ------------------ | ----- | ------- | ---- | ---------------- |
| 1 | <Item> | <Where> | <1> | planned | <…> | <budget line / spec section> |
```

## References

- Per-project artifact layout: [`CLAUDE.md`](../../CLAUDE.md) →
  *Per-project artifact layout* (`execution/`, `validation/`)
- Charter and Initiation gate: [`templates/project/charter.md`](../project/charter.md)
