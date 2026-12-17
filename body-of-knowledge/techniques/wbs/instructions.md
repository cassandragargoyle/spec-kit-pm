# WBS (Work Breakdown Structure)

## Purpose

Break the whole scope of the project into a hierarchy of deliverables and work packages, so
that nothing is forgotten and every part can be estimated, assigned and tracked. The WBS is the
base of the plan in `gantt.md`.

## Use when

- The scope is known well enough to name the main deliverables
- The project needs a plan with dates, a budget, or an earned value measurement
- Several teams or suppliers deliver parts of the result

## Do not use when

- The scope is expected to change a lot: keep a backlog instead and break down only the next
  part (see [Scrum](../../frameworks/scrum/instructions.md))
- The project is so small that a short task list is enough

## Inputs

- The Charter (`project.md`): goal and scope (in scope and out of scope)
- The specification (`spec.md`), when it exists

## Steps

1. **Start from the result.** Level 1 is the whole project. Level 2 lists the main deliverables,
   including project management itself.
2. **Break down deliverables, not activities.** Each element is a noun (a thing that will
   exist), not a verb.
3. **Follow the 100 % rule.** The children of an element together cover all of its scope, and
   nothing more. Anything out of scope of the Charter does not appear.
4. **Stop at work packages.** Stop when an element can be estimated, given to one owner, and
   finished in one reporting period or less.
5. **Number the elements** (1, 1.1, 1.1.1) and give each work package an owner and an estimate.
6. **Plan.** Turn the work packages into the tasks and milestones of `gantt.md`, and keep the
   WBS numbers in the task names, so the plan can be traced to the scope.

## Outputs

- A WBS, as a nested list or a Mermaid diagram, in `spec.md` or at the start of `gantt.md`
- Work packages with owners and estimates
- Tasks of `gantt.md` traced to the WBS numbers

## Checks

- The 100 % rule holds at every level
- Every work package has one owner and an estimate
- Nothing out of scope of the Charter appears in the WBS
- Every task of `gantt.md` belongs to a work package

## Source

The work breakdown structure is a general practice without a single owner. This text is the
kit's own description. See [manifest.json](manifest.json).
