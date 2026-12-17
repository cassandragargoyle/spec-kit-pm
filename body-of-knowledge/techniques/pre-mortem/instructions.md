# Pre-mortem Analysis

## Purpose

Find the risks a team does not say aloud. People are asked to imagine that the project has
already failed and to explain why. Explaining a failure that "happened" is easier than
predicting one, and it gives everyone permission to name doubts about the plan, the people,
or the assumptions.

## Use when

- The Charter is agreed, or nearly agreed, and the plan is still cheap to change
- Before a decision gate, a large commitment of money, or the start of a new phase
- The team is confident and nobody has challenged the plan yet
- An AI or data project depends on assumptions about data, quality, or adoption

## Do not use when

- The project has no Charter or plan yet: there is nothing concrete to imagine failing
- The decision is already made and cannot change: record risks in `risks.md` directly
- People cannot speak openly (for example the sponsor punishes bad news): fix that first,
  or collect the reasons anonymously

## Inputs

- The Charter (`project.md`): goal, scope, constraints, success criteria
- The current plan or specification, if it exists (`gantt.md`, `spec.md`)
- The existing risk register (`risks.md`), to avoid duplicates
- Participants: the Project Manager as facilitator, the team, and when possible the sponsor and
  a person from the customer side; 5 to 12 people work best

## Steps

1. **Set the scene.** Choose what is reviewed: the whole project, or the next stage when the
   pre-mortem prepares a decision gate. The facilitator states the goal and the end date of that
   project or stage, then says: "It is that date. It failed clearly. We are here to understand
   why."
2. **Write alone.** For 5 to 10 minutes every participant writes, without talking, all the
   reasons for the failure they can think of. Each reason is one short sentence.
3. **Collect in rounds.** Each participant reads one reason per round, until all reasons are
   listed. Nobody discusses or rejects a reason in this step. The facilitator records each one
   in the [pre-mortem record](templates/pre-mortem-record.md).
4. **Group.** Merge duplicates and sort the reasons into themes (for example data, people,
   scope, supplier, adoption).
5. **Rate.** For each reason, the group estimates likelihood and impact on the scale of the
   project's risk register. Use quick voting; do not spend more than one minute per reason.
6. **Choose.** Pick the reasons with the highest rating, usually 3 to 7. For each, agree a
   response (avoid, reduce, transfer, accept), a named owner, and an early warning sign.
7. **Register.** Add the chosen reasons to `risks.md` as risks, with a reference to the
   pre-mortem record. Change the plan or the Charter where a response needs it, and record
   decisions in `decisions.md`.
8. **Follow up.** At the next review, check the warning signs. Repeat the pre-mortem before the
   next decision gate or when the plan changes a lot.

## Outputs

- A pre-mortem record from the [template](templates/pre-mortem-record.md), stored in the
  project's `artifact_directory` as `pre-mortem-<YYYYMMDD>.md`
- New or updated risks in `risks.md`, each with owner, response and warning sign
- Changes of the plan or entries in `decisions.md`, where a response needs them

## Checks

- Every participant wrote reasons alone before the discussion started
- No reason was rejected in the collecting round
- Every chosen reason has exactly one named owner and a response
- Every chosen reason appears in `risks.md` and links to the record
- The record names the date, the participants and the version of the plan it reviewed

## Source

The technique was described by Gary Klein in *Performing a Project Premortem* (Harvard Business
Review, 2007). It is widely described and used; this text is the kit's own description. See
[manifest.json](manifest.json) for the source and how to obtain it.
