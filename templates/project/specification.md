# Project Specification — Specification & Template

## Convention

The specification says **what the project must achieve and how it will be recognised**, precisely
enough that the plan, risks, KPIs, and tasks can be derived from it. It lives in `spec.md` in the
project's `artifact_directory`, next to the Charter.

| | [Charter](charter.md) | Specification |
| --- | --------------------- | ------------- |
| Answers | May we, who is accountable, where are the limits | What exactly, and when is it done |
| Changes | Rarely, with the Sponsor | Continuously, by recorded decisions |
| Detail | One page | As much as the plan needs |

**A small project needs no separate file.** If the Charter's *Scope* and *Success criteria* are
precise enough to plan from, the Charter is the specification. Create `spec.md` once the detail
would make the Charter change more often than the mandate does.

## Required Sections

1. **Context**: the problem, who has it, and what happens if nothing is done.
2. **Outcomes**: the state after the project, measurable. Each links to a Charter success criterion.
3. **Requirements**: what must be delivered, each with acceptance criteria.
4. **Out of scope**: what a reader could expect but will not get.
5. **Constraints and assumptions**: an assumption has an owner who verifies it by a date.
6. **Milestones**: verifiable states with dates, not activities.
7. **Open questions**: each with a person and a date.

## Requirement Fields

| Field | Content |
| ----- | ------- |
| Identifier | `REQ-NNN`, permanent; a dropped requirement keeps its number |
| Requirement | One verifiable statement about the result, not about the work |
| Acceptance | How it will be verified, and by whom when it is not obvious |
| Priority | `must`, `should`, or `could` |
| Basis | [Source code](../sources/source-register.md), decision `D-NNN`, or Charter section |
| State | `proposed`, `agreed`, or `dropped (D-NNN)` |

## Rules

1. **The specification stays inside the Charter.** What exceeds its scope needs a changed Charter first.
2. **No requirement without a basis.** An agent that derives one itself marks it `proposed` and
   says from what.
3. **No requirement without acceptance criteria** may be `agreed`.
4. **Changing an agreed requirement needs a decision** in the
   [decision log](../decisions/decision-log.md). Correcting wording does not.
5. **No tasks, names of assignees, or working procedures.** They belong to the plan.
6. **Missing information is marked `<<TO FILL>>`**, never guessed.
7. Derived artifacts refer to requirements by identifier: plan items, risks, KPIs, and the
   *Basis* of tasks. After every change of an agreed requirement they are regenerated or checked.
8. For a project already running, specify only the **remaining** work — see
   [Gradual adoption](../../workflows/gradual-adoption.md).

## Ready for Planning

The plan may be generated when all answers are yes:

- [ ] Every Charter success criterion has an outcome
- [ ] Every `must` requirement is `agreed`
- [ ] Every agreed requirement has a basis and acceptance criteria
- [ ] Every milestone can be verified
- [ ] No open question blocks a `must` requirement

## Template

```markdown
---
project_id: <project-id>
title: <Project title> — specification
status: draft  # draft | agreed
updated: <YYYY-MM-DD>
---

# <Project title> — Specification

Charter: [project.md](project.md)

## Context

<The problem, who has it, what happens if nothing is done.>

## Outcomes

| Outcome | Measure | Charter criterion |
| ------- | ------- | ----------------- |
| <…> | <Value and date> | <Success criterion 1> |

## Requirements

| ID | Requirement | Acceptance | Priority | Basis | State |
| --- | ----------- | ---------- | -------- | ----- | ----- |
| REQ-001 | <The result …> | <Verified by …> | must | <S-D-001, section 3> | proposed |

## Out of scope

- <…>

## Constraints and assumptions

- **Constraint:** <…>
- **Assumption:** <…>, verifies <Name> by <YYYY-MM-DD>

## Milestones

| # | State reached | Date | Requirements |
| --- | ------------- | ---- | ------------ |
| 1 | <…> | <YYYY-MM-DD> | REQ-001 |

## Open questions

- <Question>, answers <Name> by <YYYY-MM-DD>
```

## Example of Requirements

| ID | Requirement | Acceptance | Priority | Basis | State |
| --- | ----------- | ---------- | -------- | ----- | ----- |
| REQ-003 | The gateway controls heating on both floors | Each room reaches the set temperature ±1 °C within 60 minutes, measured at handover | must | S-D-001, section 3; D-004 | agreed |
| REQ-004 | Residents can control heating without internet | Control from the wall panel works with the router switched off | should | S-K-011 | proposed |
| REQ-005 | Control by voice | — | could | S-J-002 | dropped (D-006) |
