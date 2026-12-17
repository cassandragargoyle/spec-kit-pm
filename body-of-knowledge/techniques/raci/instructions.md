# RACI Matrix

## Purpose

Make clear who does what. For every important activity or deliverable, the matrix shows who
does the work, who is answerable for it, whose opinion is needed, and who only needs to know.

## Use when

- Several organisations or departments take part in the project
- Responsibilities are unclear or disputed
- A methodology of the profile defines roles that must be mapped to real people

## Do not use when

- One small team does all the work and decides everything together
- The matrix would only repeat the Stakeholders table of the Charter

## Inputs

- The Stakeholders section of the Charter (`project.md`): the people and their roles
- The main deliverables or activities, for example from the [WBS](../wbs/instructions.md)

## Steps

1. **List the rows.** Take 10 to 30 deliverables, activities or decisions; not every task.
2. **List the columns.** Use roles or named people from the Stakeholders table.
3. **Fill the cells** with these letters:
   - **R** (Responsible) — does the work,
   - **A** (Accountable) — answers for the result and approves it,
   - **C** (Consulted) — gives an opinion before the work is done,
   - **I** (Informed) — is told about the result.
4. **Apply the rules.** Exactly one **A** per row. At least one **R** per row. Keep **C** and
   **I** few: each one costs time.
5. **Review** the matrix with everyone named in it, and resolve disagreements with the
   Project Manager.
6. **Record** the matrix in the Charter, in a section *Responsibilities* after *Stakeholders*,
   and bump `updated`.

## Outputs

- A RACI table in the Charter (`project.md`)

## Checks

- Every row has exactly one A and at least one R
- Every person in the matrix is in the Stakeholders table
- The Project Manager of the Charter is A for the project as a whole
- Everyone named in the matrix has seen it

## Source

The responsibility assignment matrix is a general practice without a single owner. This text is
the kit's own description. See [manifest.json](manifest.json).
