# MoSCoW Prioritisation

## Purpose

Decide in advance what is essential when time or budget is fixed. Requirements are sorted into
four groups, so that when the project runs short, it drops the right things and still delivers
a result that is worth having.

## Use when

- The deadline or the budget is fixed and the scope can vary
- Stakeholders disagree on what matters most
- A release, a sprint or a stage must be filled from a long list of requirements

## Do not use when

- Every requirement is truly mandatory (for example a regulatory scope): there is nothing to
  trade
- The list is short enough to order one by one: a simple ordered backlog is clearer

## Inputs

- The requirements or backlog items (`spec.md`, the task board)
- The fixed constraint from the Charter (deadline, budget)
- Estimates of the requirements

## Steps

1. **Agree the time frame** the priorities apply to: the project, a release, or a stage.
2. **Sort every requirement** into one group:
   - **Must have** — without it the result is useless, illegal or unsafe,
   - **Should have** — important, but there is a workaround,
   - **Could have** — wanted, dropped first when time runs short,
   - **Won't have this time** — agreed to be out of this time frame.
3. **Check the balance.** The Must haves fit in about 60 % of the available effort, so the rest
   gives room for the risks. If they do not fit, the scope or the constraint must change; record
   that in `decisions.md`.
4. **Challenge each Must have** with the question: "Would we cancel the delivery without it?"
   If the answer is no, it is a Should have.
5. **Record** the group of each requirement in `spec.md` (or as a label on the board) with the
   date of the decision.
6. **Use it.** When the project runs short, drop Could haves first, then Should haves, and
   record every drop in `decisions.md`.

## Outputs

- A MoSCoW group for each requirement in `spec.md` or on the board
- Decisions about dropped scope in `decisions.md`

## Checks

- Must haves fit in about 60 % of the effort, or a decision explains why not
- Every requirement has exactly one group
- Won't have items are written down, not only left out
- Every dropped requirement has a decision entry

## Source

MoSCoW was introduced by Dai Clegg and is part of the DSDM Agile Project Framework. It is
widely described; this text is the kit's own description. See [manifest.json](manifest.json).
