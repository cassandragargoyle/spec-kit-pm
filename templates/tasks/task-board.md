# Task Board — Convention

## Convention

The kit does not replace a task board. The team keeps its tool (Jira, Azure DevOps, Planner,
a spreadsheet, or the Markdown table below). This convention says what a task must carry so
that the board stays connected to the mandate, and later to the specification.

## Required Content of a Task

| Field | Content |
| ----- | ------- |
| Identifier | Permanent, issued by the tool |
| Task | Result to be achieved, not an activity |
| Owner | Exactly one person |
| State | One of the states below, or the tool's own mapped to them |
| Due | Date or milestone |
| **Basis** | Why the task exists: requirement `REQ-003`, decision `D-004`, source `S-J-004`, or a scope item of the Charter |

`Basis` is the only addition to common practice. Use a custom field, a label, or the first line
of the description.

## States

`todo` → `in-progress` → `done`, and `cancelled` with a reason. A blocked task stays
`in-progress` or `todo` with a note naming what blocks it. States of deliverables, up to
acceptance and payment, belong to [delivery items](../delivery/delivery-items.md).

## Rules

1. The leading source depends on the project's [adoption stage](../../workflows/gradual-adoption.md):
   the board at `anchored` and `traceable`, the specification at `spec-led` and `spec-driven`.
2. From `traceable` on, an open task without a basis is a finding: link it, or cancel it.
3. A task never changes the scope. If finishing it requires that, a decision comes first.
4. An AI agent proposes changes to the board. It MAY apply them only when the Project Manager
   has approved them.
5. The board is kept in one place. An export is a copy with a date, never edited.

## Template

For teams without a tool, as `tasks.md` in the project's `artifact_directory`:

```markdown
# Tasks — <project-id>

| ID | Task | Owner | State | Due | Basis |
| --- | ---- | ----- | ----- | --- | ----- |
| T-001 | <Result> | <Name> | todo | <YYYY-MM-DD> | <REQ-003 / D-004 / S-J-004> |
```
