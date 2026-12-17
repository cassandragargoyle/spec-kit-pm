# Scrum

## Purpose

Deliver a complex product in short, fixed cycles (sprints), so that a usable increment exists
often and the plan is adjusted to what the team learns. The rules are defined in the Scrum
Guide; this module says how a project managed with the kit uses them.

## Use when

- The requirements will change or become clear only during the work
- One team of up to about ten people delivers a product that can be shown often
- A person can be the Product Owner and decide about the order of the work

## Do not use when

- The work is a fixed sequence of known steps (for example a migration with a fixed procedure)
- Nobody can take the Product Owner role with real authority
- More teams work on one product: add a scaling framework, for example
  [Nexus](../nexus/manifest.json) or [LeSS](../less/manifest.json)

## Inputs

- The Charter (`project.md`): goal, scope, constraints
- The specification (`spec.md`) or the task board of the team as the source of the backlog
- Named people for the Product Owner and the Scrum Master accountabilities

## Steps

1. **Name the accountabilities.** Record the Product Owner, the Scrum Master and the developers
   in the Stakeholders section of the Charter. The Project Manager of the Charter stays the one
   accountable person for the project; when it is a different person from the Product Owner,
   record in `decisions.md` who decides what.
2. **Build the Product Backlog.** Derive it from `spec.md`, ordered by value. Use
   [MoSCoW](../../techniques/moscow/instructions.md) when time or budget is fixed.
3. **Fix the sprint length.** One to four weeks, the same for the whole project. Plan the
   sprints as a series in `gantt.md`, with the milestones of the Charter on sprint ends.
4. **Run each sprint.** Sprint Planning (sprint goal and selected work), Daily Scrum, Sprint
   Review with stakeholders, and Sprint Retrospective.
5. **Connect to the kit.** After each Sprint Review, update `spec.md` when the scope changed, the
   risks in `risks.md`, and the status report. A change of scope or of a milestone is an entry
   in `decisions.md`.
6. **Define Done.** Agree the Definition of Done at the start, record it in `spec.md`, and use
   it as the acceptance basis of each increment.

## Outputs

- A Product Backlog (on the task board or in `tasks.md`)
- Sprints and milestones in `gantt.md`
- An increment that meets the Definition of Done at the end of every sprint
- Updated `spec.md`, `risks.md` and status reports after every Sprint Review
- Changes of scope or of milestones in `decisions.md`

## Checks

- The Product Owner and the Scrum Master are named people in the Charter
- The sprint length did not change without a decision
- Every sprint ends with a Review that stakeholders attended
- Scope changes are in `decisions.md`, not only on the board

## Source

The rules of Scrum are defined in *The Scrum Guide* by Ken Schwaber and Jeff Sutherland,
offered under the Creative Commons Attribution-ShareAlike 4.0 licence. This text is the kit's
own description of how a kit project uses Scrum and does not reproduce the guide. See
[manifest.json](manifest.json) for the source.
