# Stage-Gate

## Purpose

Spend money on an uncertain project step by step. The work runs in stages, and after each stage
a gate decides whether the project deserves the next, larger investment. A project that should
stop is stopped early, when stopping is still cheap.

## Use when

- The project develops something new and its value is uncertain
- The investment grows a lot from stage to stage (exploring, building, launching)
- A sponsor or a board must be able to stop or redirect the project on evidence

## Do not use when

- The project only executes a known, fully funded scope: the gates add delay without a real
  decision
- No one with the authority to stop the project takes part in the gates: a gate without a
  decision maker is only a meeting

## Inputs

- The Charter (`project.md`): sponsor, goal, constraints
- The lifecycle of the project profile (`project-profiles/<id>/lifecycle.json`), when the
  Charter names a profile: it defines the stages and gates
- The criteria the sponsor uses to decide

## Steps

1. **Define stages and gates.** Use the lifecycle of the profile, or agree 3 to 5 stages with
   the sponsor. For each gate, write the criteria, the evidence expected, and who decides.
   Record the gates as milestones in `gantt.md`.
2. **Plan only the next stage in detail.** The later stages stay rough until their gate.
3. **Work the stage.** The team produces the evidence the next gate needs, not more.
4. **Prepare the gate.** Before the gate, collect the evidence in a short gate brief from the
   [template](templates/gate-brief.md), stored as `gate-<gate id>.md` in the project's
   `artifact_directory`: results, updated business case, top risks from `risks.md`, the plan and
   budget of the next stage.
   Run a [Pre-mortem](../../techniques/pre-mortem/instructions.md) on the next stage when
   it is costly.
5. **Decide.** The named decision maker decides one of:
   - **go** — fund and start the next stage,
   - **kill** — stop the project,
   - **hold** — keep the project, but do not start the next stage now,
   - **recycle** — repeat or change the current stage.
6. **Record.** Record the decision, its reasons and conditions in `decisions.md`, and update
   `gantt.md`. A go with conditions lists them with owners and dates.

## Outputs

- Gates as milestones in `gantt.md`
- A gate brief `gate-<gate id>.md` for each gate
- A decision for each gate in `decisions.md`

## Checks

- Every gate has written criteria before the stage starts
- Every gate decision is one of go, kill, hold, recycle, made by a named person
- A kill is possible: the sponsor confirmed which result would stop the project
- The plan of a stage was detailed only after its gate passed

## Source

The idea of stages and gates for product development is widely described. The name
"Stage-Gate" comes from Robert G. Cooper; Stage-Gate® is a registered trademark of Stage-Gate
Inc.; this text is the kit's own description of a phase-gate process. See
[manifest.json](manifest.json) for the source and how to obtain it.
