# Project Principles

> Česky: [README.cs.md](README.cs.md) — convenience translation; **this English file takes precedence**.

A principle is a way of working a project commits to, written so that people can follow it and
an AI agent can check it. "Reuse what works" is a wish; [Copy & Adapt](copy-and-adapt.md) says in
which steps, with what result, and how to tell that it did not happen.

These are principles **of projects**, chosen one by one. The *Core Principles* in the
[README](../README.md) describe the kit itself and always apply.

## Catalogue

| Principle | Status | In one sentence |
| --------- | ------ | --------------- |
| [Copy & Adapt](copy-and-adapt.md) | draft | Start from a solution that already works, change only what must differ, and pass the result on |
| [AI-Dominant Project](ai-dominant.md) | draft | Manage a delivery of AI by evidence of its quality, from the agreed measure to operation |

## How It Differs from Other Parts of the Kit

| Part | Answers |
| ---- | ------- |
| **Principle** | How do we want to proceed, and how do we recognise it |
| [Workflow](../workflows) | What are the steps of one activity |
| [Instruction (`MI-XNNN`)](../templates/methodology/instruction-registry.md) | Which single rule must a document meet |
| [Decision (`D-NNN`)](../templates/decisions/decision-log.md) | What did this project decide |

## Using a Principle in a Project

1. **Choose.** Say it when starting the project, see [Asking for principles](#asking-for-principles), or add its identifier to `principles` in the Charter, and say in the Charter section
   *Principles* why it was chosen. One to three are enough; a principle nobody checks only adds text.
2. **Record.** Keep the record the principle prescribes in `principles/<id>.md` in the project's
   `artifact_directory`.
3. **Check.** Go through the principle's *Checks* at the points it names, at the latest before
   every milestone.
4. **Deviate openly.** Not following a step is allowed with an entry in the decision log. Silently
   skipping it is a finding.
5. **Report back.** At the end, record what worked and propose a change of the principle itself.

## Asking for Principles

Principles are asked for in plain words, in any language, when starting the project:

```text
/specpm.init Invoice processing for Acme. An AI project, and Copy & Adapt,
because a similar one was delivered here: ../acme-contracts-2025
```

The agent

1. matches the words to principles by `id`, `name`, `aliases`, and meaning, and says which it
   understood, including the reason the requester gave,
2. writes them to the Charter: identifiers to `principles`, reasons to the section *Principles*,
3. creates the record of each principle in `principles/` from its *Record* template and fills in
   what is already known, e.g. the named project as the first candidate of *Identify*,
4. reads the named project when it can, and lists what it could not open,
5. with more principles, follows their *Combination* section.

```yaml
principles: [ai-dominant, copy-and-adapt]
```

When two principles demand opposite things and no *Combination* section settles it, the Project
Manager decides, with an entry in the decision log.

A principle never overrides the Charter, the contract, or the Initiation gate.

## What the AI Agent Does

- Reads the principles named in the Charter before planning, and reflects their steps in the plan.
- Runs the *Checks* in every review and reports each as met, not met, or not yet due, with evidence.
- MAY propose a principle whose *Use when* fits the project. It MUST NOT add one by itself.
- MUST NOT mark a check as met without evidence it can name.

## Writing a Principle

One file per principle, named `<id>.md`. An organisation keeps its own in
`profiles/<org>/principles/` in the same format; with the same identifier, it replaces the one here.

| Section | Content |
| ------- | ------- |
| Statement | The principle in one or two sentences, without conditions |
| Why | What goes wrong without it |
| Use when / Do not use when | Conditions that can be answered yes or no |
| Steps | For each: goal, what to do, result, and the gate to the next step |
| Checks | Questions with evidence that proves the answer |
| Failure modes | How it fails although it looks followed |
| Combination | Optional: how to proceed together with another principle |
| Record | Template of what the project keeps |

Front matter: `id`, `name`, `aliases` (other words people use for it), `status`, `updated`. Status is `draft` (being tuned, MAY change at any
time), `active` (proven in at least one finished project), or `retired` (replaced, kept for older
projects).

A Czech translation is optional and named `<id>.cs.md`. Its front matter has `translation_of`,
`authoritative: false`, and in `translated` the `updated` value of the English version it matches.
Agents work with the English version.
