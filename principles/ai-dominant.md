---
id: ai-dominant
name: AI-Dominant Project
aliases: [AI project, AI delivery, AI-first project]
status: draft
updated: 2026-12-17
---

# AI-Dominant Project

> Česky: [ai-dominant.cs.md](ai-dominant.cs.md) — convenience translation; **this English file takes precedence**.

## Statement

When the main thing delivered is an AI capability, manage the project by evidence of its quality:
agree how the result is measured before it is built, prove it on real data before investing, and
plan its operation from the start.

## Why

Ordinary software either meets a requirement or does not. An AI system is right in some share of
cases, the share is unknown at the beginning, depends on the customer's data, and changes in
operation. A project that promises a function and a date, and looks at quality during acceptance,
finds out too late, and has no agreed way to say whether it is finished.

## Use when

- The benefit stands or falls with the quality of AI output: answers, predictions, recognition,
  generated content, or actions of an agent
- Quality on the customer's data is not known in advance
- People will decide or act on the output

## Do not use when

- AI is only a tool of the team, e.g. for writing code or minutes
- AI is a minor function and the delivery makes sense without it
- A finished AI product is only being licensed and nobody can influence its quality; then use
  steps 1, 5, and 6

## Steps

```text
Frame → Data → Prove ──go──→ Build → Introduce → Operate
                 │                                  │
                 └── stop or reframe                └── quality drops: back to Data or Prove
```

### 1. Frame

**Goal:** agree what is being solved, how success is measured, and what an error costs.

1. Describe the decision or work the AI should improve, and how it is done today, with numbers.
2. Ask whether AI is needed. A rule, a form, or a search is cheaper when it is enough.
3. List the kinds of errors, who bears each, and which must never happen.
4. Choose quality measures with a threshold for **go** and for **stop**, and who decides.
5. Classify the use under the legislation in force, in the EU the AI Act (Regulation 2024/1689)
   and data protection, and record the organisation's role, e.g. provider or deployer.

**Result:** baseline, measures with thresholds, error list, and legal classification in the Charter
and the specification.

**Gate:** the Sponsor accepts that the project may end after *Prove*, and the budget of the phases
up to it is separate.

### 2. Data

**Goal:** know that the data exists, may be used, and represents reality.

1. Verify access to real data, not only a description of it.
2. Clarify rights, personal data, confidentiality, and where data may be processed.
3. Build an **evaluation set** from real cases, including difficult and rare ones. Correct answers
   come from people who know the work.
4. Keep the evaluation set apart from anything used for development.

**Result:** data inventory with rights, and an evaluation set with an owner and a version.

**Gate:** the evaluation set is approved by the people who will use the result.

### 3. Prove

**Goal:** find out cheaply whether the thresholds can be reached.

1. Build the simplest thing that can be measured; no integration, no interface.
2. Measure it on the evaluation set against today's way of working and against the simplest alternative.
3. Read the errors, not only the averages. Check the errors that must never happen one by one.
4. Estimate the cost of one case in operation and the response time.

**Result:** measured values with the version of the model, prompts, and data.

**Gate:** decision in the decision log: go, reframe, or stop. Stopping here is a successful result
of this step.

### 4. Build

**Goal:** turn the proven core into a system that may be relied on.

1. Design human oversight: who checks what, what they see, and how they reject the output.
2. Design behaviour for uncertainty and failure: refuse, hand over to a person, fall back.
3. Protect it: access rights, untrusted input such as instructions hidden in documents, limits on
   what an agent may do, and leakage of data to the supplier of the model.
4. Make evaluation repeatable and run it on every change of model, prompt, data, or tools.
5. Log inputs, outputs, and versions within the limits of data protection.

**Result:** integrated system, automated evaluation, operating instructions.

**Gate:** thresholds hold in the integrated system, not only in the experiment.

### 5. Introduce

**Goal:** let people and the system get used to each other safely.

1. Widen in stages: in parallel without effect, then as a proposal a person confirms, then
   independently only where an error is cheap and reversible.
2. Teach users what the system cannot do and how to report an error.
3. Measure real use and how often people correct the output, not only satisfaction.

**Result:** results of each stage, trained users.

**Gate:** each wider stage is approved on the measured results of the previous one.

### 6. Operate

**Goal:** keep the quality after the project team leaves.

1. Name an owner of quality, separately from the operator of the technology.
2. Monitor quality, cost, and changes in the input data, with limits that trigger a reaction.
3. Plan for a change or withdrawal of the model by its supplier: repeat the evaluation, keep a way back.
4. Extend the evaluation set with errors found in operation.

**Result:** operating plan with an owner, limits, budget, and a procedure for switching it off.

**Gate:** the owner accepts the system, including the means to evaluate it again.

## Checks

| # | When | Question | Evidence |
| --- | ---- | -------- | -------- |
| 1 | Before the Charter is active | Are there measures with thresholds for go and stop? | Success criteria |
| 2 | Before the Charter is active | Is today's result known in numbers? | Baseline with a source |
| 3 | Before the Charter is active | Is the use classified under the legislation in force? | Record with date and author |
| 4 | Before *Prove* | Do users confirm the evaluation set, and is it kept apart? | Version and approval |
| 5 | Before *Build* | Was the decision made on measured values? | `D-…` with the measurement |
| 6 | Before *Introduce* | Is it clear who checks the output and how they reject it? | Operating instructions |
| 7 | Before *Introduce* | Were misuse and untrusted input tested? | Test report |
| 8 | Before acceptance | Do thresholds hold on real operation? | Measurement over an agreed period |
| 9 | Before closing | Is there an owner of quality with a budget and a way to switch it off? | Operating plan |

## Failure modes

| Looks like | Really is |
| ---------- | --------- |
| A convincing demonstration | Selected examples; nobody measured the rest |
| "Accuracy 95 %" | Measured on easy cases, or on data used during development |
| A pilot that never ends | No threshold for stop was agreed |
| "A human checks it" | Nobody has the time, and people confirm everything |
| Accepted and handed over | Nobody repeats the evaluation after the model changes |
| A fixed price for a fixed quality | The risk of the unknown was sold before *Prove* |

## Combination

### With Copy & Adapt

A similar solution delivered before saves most of the work, but **proven quality does not transfer**:
it was measured on other data.

| Part of the original | Take over | What must be done here |
| -------------------- | --------- | ---------------------- |
| Architecture, integration, operation | Yes | Compare conditions as in *Adapt* |
| Measures, evaluation procedure, error list | Yes, the most valuable part | Thresholds agreed anew |
| Prompts, configuration, tools | As a starting point | Evaluate on local data |
| Trained model, fine-tuning | Only with the right to it | Check what data it carries, evaluate |
| Evaluation set, training data | No, unless the right is explicit | Build from local cases |
| Measured quality and benefit | Only as an estimate | Measure again |

Joint order of steps:

1. *Identify* together with *Frame*: the original is judged by its measured quality, not by its demonstration.
2. *Copy*, then *Data*.
3. *Adapt* together with *Prove*: the copied solution is measured **unchanged** first. The result
   shows what really has to be adapted.
4. *Build* and *Introduce* contain *Validate*.
5. *Operate* together with *Standardize*: the pattern includes the evaluation procedure and its results.

## Record

Keep in `principles/ai-dominant.md` in the project's `artifact_directory`:

```markdown
# AI-Dominant Project — <project-id>

## 1. Frame

- **Work to be improved:** <…>
- **Why a simpler solution is not enough:** <…>
- **Legal classification:** <…>, role <provider / deployer>, assessed by <Name> on <YYYY-MM-DD>

| Measure | Today | Stop below | Go from | Source |
| ------- | ----- | ---------- | ------- | ------ |
| <…> | <…> | <…> | <…> | <S-…> |

| Error | Who bears it | Tolerated |
| ----- | ------------ | --------- |
| <…> | <…> | <never / up to …> |

## 2. Data

| Data | Right to use | Personal data | Verified |
| ---- | ------------ | ------------- | -------- |
| <…> | <Basis> | <yes / no> | <YYYY-MM-DD> |

Evaluation set: version <…>, <number> cases, approved by <Name>

## 3. Measurements

| Date | Stage | Model and version | Evaluation set | Result | Decision |
| ---- | ----- | ----------------- | -------------- | ------ | -------- |
| <…> | <Prove / Build / Introduce / Operate> | <…> | <…> | <…> | <D-…> |

## 4. Operation

- **Owner of quality:** <Name>
- **Evaluation repeated:** <on every change / monthly>
- **Switching off:** <who and how>
```
