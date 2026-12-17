# Decision Log — Specification & Template

## Convention

The decision log answers, months later, **what was decided, by whom, why, and on what basis**.
It is one file, `decisions.md`, in the project's `artifact_directory`. New entries go to the end.

Log a decision when at least one is true:

- it changes the scope, a deadline, the budget, or acceptance criteria,
- it chooses between options that were really considered,
- it would be expensive to reverse,
- somebody will later ask why.

Everyday coordination does not belong here; it stays on the task board.

## Entry Fields

| Field | Required | Content |
| ----- | -------- | ------- |
| Identifier | yes | `D-NNN`, next free number, permanent |
| Title | yes | The decision itself in a few words, not the topic: "Deliver in two stages" |
| Status | yes | `proposed`, `accepted`, `rejected`, or `superseded by D-NNN` |
| Date | yes | Day of the decision; for `proposed` the day of the proposal |
| Decided by | yes | Named person with the authority to decide; empty only for `proposed` |
| Basis | yes | [Source codes](../sources/source-register.md), e.g. `S-J-004`; words when no document exists |
| Affects | yes | Requirements, milestones, or tasks that change; "nothing" is a valid answer |
| Context | yes | The situation and the problem, two or three sentences |
| Decision | yes | What applies from now on |
| Options considered | when there were any | Each rejected option with its reason |
| Consequences | yes | What gets better, what gets worse, what has to be done |

## Rules

1. **An accepted decision is not edited.** A change of mind is a new entry; the old one gets
   `superseded by D-NNN` and stays.
2. **A number is never reused**, not even for a rejected proposal.
3. **People decide.** An AI agent MAY draft an entry as `proposed`. It MUST NOT set `accepted`
   without a named person who decided and a basis that shows it.
4. **Missing reasons are not invented.** Write "reason not recorded" instead.
5. **Scope changes are applied at once.** The same change updates the specification, or the
   Charter when the project has no separate one. Changes to the Charter need the Sponsor.
6. **A decision from a meeting** is copied here from the minutes, with the code of the minutes as
   its basis. The log is the valid wording.
7. Decisions made before the log was started are added only when somebody refers to them, with
   their original date.

## Template

```markdown
# Decision Log — <project-id>

| ID | Decision | Status | Date |
| --- | -------- | ------ | ---- |
| [D-001](#d-001-title) | <Title> | accepted | <YYYY-MM-DD> |

## D-001: <Title>

- **Status:** accepted
- **Date:** <YYYY-MM-DD>
- **Decided by:** <Full name (role)>
- **Basis:** <S-J-004>
- **Affects:** <REQ-003, milestone 2>

**Context.** <What situation forced a decision.>

**Decision.** <What applies from now on.>

**Options considered.**

- <Option>: rejected, <reason>

**Consequences.** <What gets better, what gets worse, what has to be done.>
```

## Example

```markdown
## D-004: Deliver the gateway in two stages

- **Status:** accepted
- **Date:** 2026-05-12
- **Decided by:** Jane Doe (Sponsor)
- **Basis:** S-J-004, S-K-011
- **Affects:** REQ-003, milestone 2

**Context.** The supplier confirmed only half of the sensors for May. Waiting for the rest would
move the acceptance of the whole system by six weeks.

**Decision.** The ground floor is delivered and accepted in May, the first floor in July.

**Options considered.**

- Wait for the complete delivery: rejected, the customer moves in on 1 June
- Use sensors of another brand: rejected, they are not covered by the maintenance contract

**Consequences.** The customer can use the ground floor on time. Acceptance takes place twice
and the installation team travels one more time.
```

## References

- [Meeting minutes](../meetings/minutes.md), [Project specification](../project/specification.md)
