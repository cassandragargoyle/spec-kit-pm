# Workflow: Gradual Adoption

How a project run in the established way — charter, specification, task board, meeting
minutes — starts using the kit while it is running, and moves to spec-driven management step
by step.

The established practices are not a mistake to be corrected first. They are supported as they
are, and a project MAY stay at any stage permanently.

## Principles

1. **Nothing stops.** The team keeps its board, meetings, and tools. The kit is added next to them.
2. **One leading source at every stage.** The stage says what wins when the board and the
   specification disagree. Two sources without this rule drift apart.
3. **No bulk migration.** Old tickets and minutes stay where they are. Only what is still valid
   and open is linked.
4. **Each stage pays off on its own.** Move on only when the exit criteria are met and the next
   stage solves a problem the project really has.
5. **Going back is allowed.** Change the stage in the Charter and record why in the decision log.

## Stages

The current stage is in the Charter, field `adoption_stage`. A Charter without the field is at
`spec-driven`.

| Stage | Who leads | What the kit adds | What the AI agent does |
| ----- | --------- | ----------------- | ---------------------- |
| `anchored` | Task board and existing plan | Charter, minutes, source register | Drafts minutes, summarises, answers with references |
| `traceable` | Task board and existing plan | Decision log; each open task names its basis | Reports tasks without a basis and scope without tasks |
| `spec-led` | Specification | Project specification of the remaining work | Proposes board changes after each specification change; people approve them |
| `spec-driven` | Specification | Generated plan, risks, KPIs, reports | Generates the artifacts; the board is a view of the plan |

## Mapping of Established Practices

| Today | In the kit | What changes over time |
| ----- | ---------- | ---------------------- |
| Project charter, contract, order | [Charter](../templates/project/charter.md) | From a filed document to a gate agents check |
| Specification, bill of quantities | [Project specification](../templates/project/specification.md), [delivery items](../templates/delivery/delivery-items.md) | From background reading to the source of the plan |
| Task board | [Task board convention](../templates/tasks/task-board.md) | From the leading source to a view of the plan |
| Meeting minutes | [Minutes](../templates/meetings/minutes.md) | From an archive to the source of decisions and tasks |
| Manual schedule | [Gantt](../templates/roadmap/gantt.md) | From manual upkeep to regeneration |
| Status report | Written from the board, later generated | From manual writing to review |

## Steps

### 1. Enter: `anchored`

1. Draft the Charter **retroactively** from the contract, order, or mandate that already exists.
   `created` is today's date; the project's real start belongs to *Constraints*. Mark what cannot
   be found `<<TO FILL>>`, do not reconstruct it from memory.
2. Set `adoption_stage: anchored` and name the board and the current plan in the Charter section
   *Existing management*.
3. Have the Sponsor confirm the Charter. It describes an agreement already in force, so only
   differences need discussion.
4. Write minutes of the next meeting by the [template](../templates/meetings/minutes.md). Do not
   rewrite old ones; register those still referred to as sources.

**Exit:** the Charter is `active`, minutes of new meetings exist, and the board's location is known.

### 2. `anchored` → `traceable`

1. Start the [decision log](../templates/decisions/decision-log.md) with decisions made from now on. Add older ones only when somebody
   refers to them.
2. Give each **open** task its basis by the [task board convention](../templates/tasks/task-board.md).
3. Let the agent compare the board with the Charter's scope. Resolve each finding: link it, close
   the task, or change the scope by a recorded decision.

**Exit:** no open task without a basis, and no scope item without a task or a recorded reason.

### 3. `traceable` → `spec-led`

1. Write the [project specification](../templates/project/specification.md) of the **remaining** work, from the Charter, the decision log,
   and the open tasks. Finished work is not specified again.
2. Pick one part of the project, e.g. one milestone, and change its specification first and the
   board second. Extend to the rest when it works.
3. Record in the decision log the date from which the specification leads.

**Exit:** for one whole reporting period, every change of scope started in the specification.

### 4. `spec-led` → `spec-driven`

1. Generate the plan and compare it with the manual one. Explain every difference before
   switching.
2. Retire the manual plan: keep it, mark it as replaced, stop updating it.
3. Generate risks, KPIs, and status reports from the specification.

**Exit:** nothing is maintained by hand in two places.

## Where to Stop

- **Delivery of hardware, services, or construction:** often `traceable` or `spec-led`. Contracts
  and acceptance records stay the binding documents.
- **Project near its end:** `anchored` is enough. Moving on would cost more than it returns.
- **Customer prescribes the method or the tool:** stay where the contract allows; `traceable`
  can usually be kept internally.
- **New project:** start at `spec-driven`, or at `traceable` when the team is new to the kit.

## Inputs

- Contract, order, or mandate; current specification and plan
- Access to the task board, at least an export
- Named Project Manager and Sponsor

## Outputs

- Active Charter with `adoption_stage`
- Minutes, source register, and decision log kept from the entry on
- From `spec-led`: the project specification

## References

- [Project initiation](project-initiation.md), [PM agent](../agents/pm.md#adoption-stage)
- [ADR-0004](../docs/adr/0004-support-classical-projects.md)
