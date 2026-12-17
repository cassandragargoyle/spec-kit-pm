# Gate Brief — Template

Copy the block below to `gate-<gate id>.md` in the project's `artifact_directory` (for example
`gate-go-to-build.md`; without a project profile, use a short name of the gate) and fill it in
before the gate. The steps are in [instructions.md](../instructions.md).

````markdown
# Gate <gate name> — <project_id>

Project: [<title>](project.md) (`<project_id>`)
Gate: <gate id> after the stage <stage>, planned for <YYYY-MM-DD>
Decided by: <name> (<role in the Charter, e.g. sponsor>)
Allowed decisions: <go / kill / hold / recycle>

## Criteria and Evidence

| Criterion | Evidence | State |
| --- | --- | --- |
| <criterion of the gate> | <link to the result, measurement, or record> | <met / not met / open> |

## Business Case

<What changed since the last gate: expected benefits, costs, and assumptions.>

## Top Risks

| Risk in risks.md | Response | Owner |
| --- | --- | --- |
| <risk id> | <response> | <name> |

## Next Stage

- Plan: <link to gantt.md or the stage plan>
- Budget: <amount>
- What would stop the project at the next gate: <result>

## Decision

To be recorded in `decisions.md` as <D-NNN> after the gate: decision, reasons, conditions with
owners and dates.
````
