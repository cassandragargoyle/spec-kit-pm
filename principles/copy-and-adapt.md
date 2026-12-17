---
id: copy-and-adapt
name: Copy & Adapt
aliases: [copy and adapt, reuse, follow an earlier project]
status: draft
updated: 2026-12-17
---

# Copy & Adapt

> Česky: [copy-and-adapt.cs.md](copy-and-adapt.cs.md) — convenience translation; **this English file takes precedence**.

## Statement

Start from a solution that demonstrably works, take it over as a whole, change only what must
differ, prove that it works here too, and leave a pattern for the next project.

## Why

Projects solve again what has been solved, and repeat mistakes somebody has already paid for. The
opposite failure is just as common: a solution is copied without the conditions that made it work.

## Use when

- A comparable problem has been solved, in the organisation or elsewhere
- Its results can be verified, not only presented
- Its documentation or its people are available

## Do not use when

- The difference from existing solutions is the very purpose of the project
- Nobody can say why the original works
- The right to reuse it cannot be obtained

## Steps

```text
Identify → Copy → Adapt → Validate → Standardize
    ▲                        │            │
    └──── no fit, no proof ──┘            └──→ input of Identify in the next project
```

### 1. Identify

**Goal:** choose the solution to start from, with evidence that it works.

1. Describe the problem and the expected benefit first, so the search is not led by what is at hand.
2. Find candidates: own finished projects and patterns, partners, suppliers, public references.
3. Compare them by similarity of the problem, proven results, similarity of conditions (size,
   technology, regulation, people), availability of documentation and people, and the right to reuse.
4. Ask the people who run the original what they would do differently today.

When the requester already names the original, it is the first candidate, not the result. Verify it
the same way; looking for others may be skipped with a recorded reason.

**Result:** one chosen original with reasons, the rejected candidates, or the finding that none fits.

**Gate:** the result of the original is confirmed by a source, not by its author's presentation
alone. When nothing fits, the principle ends here with a recorded decision.

### 2. Copy

**Goal:** take over the whole, including what is not visible.

1. Confirm the right to reuse: licence, contract, confidentiality towards the original customer.
2. Take over architecture, processes, documentation, and experience, including known problems,
   abandoned variants, and real costs.
3. List the parts taken over, and for each the reason it exists in the original.
4. Remove names, data, and secrets of the original customer.

**Result:** an inventory of what was taken over, with the version of the original.

**Gate:** for every part somebody can say why it is there. Nothing has been improved yet.

### 3. Adapt

**Goal:** change as little as possible, and know why.

1. Compare the conditions of the original with those here: organisation, risks, requirements,
   legislation, existing systems, people's skills.
2. Give every part one verdict: **keep**, **change**, **drop**, or **add**.
3. Justify each change, drop, and addition by a requirement, risk, or constraint. "We are used to
   something else" is not a reason.
4. Assess what the change breaks: which experience from the original stops being valid.

**Result:** the list of differences, projected into the specification and the risk register.

**Gate:** every difference has a reason. When most parts are changed, return to *Identify*: it is
a new solution and should be planned as one.

### 4. Validate

**Goal:** prove that it works here, not that it worked there.

1. Set KPIs and their current values **before** deployment; take targets from the original's real results.
2. Verify on a limited scale first: function, then benefit.
3. Test the changed and added parts most. Nothing from the original proves them.
4. Compare with the original and explain the deviations, better ones too.

**Result:** measured values against targets, and the verdict: standardize, adjust, or stop.

**Gate:** KPIs are met, or the responsible person accepts the deviation in the decision log.

### 5. Standardize

**Goal:** make the next project cheaper than this one.

1. Separate what is general from what is specific to this project.
2. Write the pattern: problem, conditions of use, solution, what to adapt, known pitfalls,
   results achieved, contact person.
3. Give it an owner and a place where the next *Identify* will find it.
4. Send the findings back to the owner of the original.

**Result:** a reusable pattern with an owner.

**Gate:** somebody outside the project understands from the pattern whether it fits them.

## Checks

| # | When | Question | Evidence |
| --- | ---- | -------- | -------- |
| 1 | Before planning | Was more than one candidate considered, or is there a reason why not? | Candidates in the record |
| 2 | Before planning | Is the result of the original verified independently of its author? | Source code `S-…` |
| 3 | Before planning | Do we have the right to reuse it? | Licence, contract, or consent |
| 4 | Before implementation | Does every difference have a reason? | `REQ-…`, risk, or `D-…` in the record |
| 5 | Before deployment | Are the initial KPI values known? | Values with a date |
| 6 | Before acceptance | Were the changed parts tested here? | Acceptance record |
| 7 | Before closing | Is there a pattern with an owner? | Link to the pattern |

## Failure modes

| Looks like | Really is |
| ---------- | --------- |
| "We took it over from project X" | Only the documents were copied, not the experience; the same mistakes follow |
| Copying a success story | The result was never verified, or depended on one person or a special condition |
| A hundred small adaptations | A new solution with the costs of both approaches |
| "It works there, so it works" | *Validate* was skipped |
| The pattern is the project's documentation with a new title | Nobody can tell the general from the specific |
| Copying from a customer's project | A breach of confidentiality |

## Combination

With [AI-Dominant Project](ai-dominant.md#with-copy--adapt): the solution is taken over, its measured
quality is not.

## Record

Keep in `principles/copy-and-adapt.md` in the project's `artifact_directory`:

```markdown
# Copy & Adapt — <project-id>

## 1. Identify

Problem and expected benefit: <…>

| Candidate | Similarity | Proven result | Right to reuse | Verdict |
| --------- | ---------- | ------------- | -------------- | ------- |
| <Project or solution> | <…> | <Value, S-D-001> | <Basis> | chosen |
| <…> | <…> | <…> | <…> | rejected: <reason> |

## 2. Copy

Original: <name, version, date>, contact <Name>

## 3. Adapt

| Part | Purpose in the original | Verdict | Reason | Impact |
| ---- | ----------------------- | ------- | ------ | ------ |
| <Architecture / process / document> | <…> | keep | — | — |
| <…> | <…> | change | <REQ-003 / D-004> | <What must be proven again> |

## 4. Validate

| KPI | Original | Here before | Target | Here after |
| --- | -------- | ----------- | ------ | ---------- |
| <…> | <…> | <Value, date> | <…> | <Value, date> |

Verdict: <standardize / adjust / stop>, decided in <D-NNN>

## 5. Standardize

- **Pattern:** <link>
- **Owner:** <Name>
- **Returned to the owner of the original:** <what, when>
```
