# AI Innovation Project

A project profile for developing a new AI or data product whose value is not yet proven. The
machine-readable definition is in [manifest.json](manifest.json) (the modules) and
[lifecycle.json](lifecycle.json) (the phases and gates). This file explains the choice for
people.

## When to Choose It

- The project builds a model, an analysis or a data product, not only infrastructure
- It is uncertain whether the data can deliver the needed quality, or whether users will use
  the result
- A sponsor funds the project step by step and must be able to stop it

For an AI delivery with a proven value and a fixed scope, a simpler profile is enough.

## Role of Each Module

| Module | Role in this profile |
| ------ | -------------------- |
| [ISO 21502](../../body-of-knowledge/standards/iso-21502/manifest.json) | Reference for good practice of project management; licensed, the team uses its own copy |
| [PRINCE2](../../body-of-knowledge/methodologies/prince2/manifest.json) | Governance: business justification, management by stages and by exception; licensed, the team uses its own copy |
| [CRISP-DM](../../body-of-knowledge/methodologies/crisp-dm/instructions.md) | Lifecycle of the data and model work, with planned loops |
| [Stage-Gate](../../body-of-knowledge/frameworks/stage-gate/instructions.md) | Decision gates between the phases of the [lifecycle](lifecycle.json) |
| [Scrum](../../body-of-knowledge/frameworks/scrum/instructions.md) | Delivery of the planning, development and launch phases in sprints |
| [Lean Startup](../../body-of-knowledge/approaches/lean-startup/instructions.md) | Experiments that test the value hypotheses before the build |
| [RACI](../../body-of-knowledge/techniques/raci/instructions.md) | Responsibilities across the business, data and delivery people |
| [Pre-mortem](../../body-of-knowledge/techniques/pre-mortem/instructions.md) | Risks before the costly gates |
| [WBS](../../body-of-knowledge/techniques/wbs/instructions.md) | Scope of the build, the base of `gantt.md` |
| [MoSCoW](../../body-of-knowledge/techniques/moscow/instructions.md) | Priorities when time and budget are fixed |

The profile also proposes the principle [AI-Dominant Project](../../principles/ai-dominant.md):
it manages the delivery by evidence of the quality of the model.

## Lifecycle

```mermaid
flowchart LR
    I[Initiation] --> G1{Idea screen}
    G1 --> D[Discovery] --> G2{Go to build}
    G2 --> P[Planning] --> G3{Plan approval}
    G3 --> B[Development] --> G4{Go to launch}
    G4 --> L[Launch] --> G5{Post-launch review}
    G5 --> C[Closing]
```

Each gate is decided by the sponsor: go, kill, hold or recycle, as listed for the gate in
[lifecycle.json](lifecycle.json). The decision goes to `decisions.md`.

*Go to build* decides whether the build is funded at all: a go opens the planning of the build,
and *Plan approval* then releases development on the approved plan. One
[Pre-mortem](../../body-of-knowledge/techniques/pre-mortem/instructions.md) on the stages after
*Go to build* serves both gates; repeat it before *Plan approval* only when the plan changed a
lot.

## Relation to the Principle AI-Dominant

The steps of [AI-Dominant Project](../../principles/ai-dominant.md) run inside the phases of the
profile. The principle owns its checks; the profile adds only where they are decided.

| Step of the principle | Phase of the profile | Gate of the principle decided at |
| --------------------- | -------------------- | -------------------------------- |
| Frame | Initiation | Idea screen |
| Data, Prove | Discovery | Go to build |
| Build | Planning, Development | Go to launch |
| Introduce | Launch | Post-launch review |
| Operate | after Closing | Acceptance of the owner in Closing |

The decisions of the principle map to the gate decisions: **go** is go, **reframe** is recycle,
**stop** is kill.

## Using the Profile

1. Name the profile in the Charter: `project_profile: ai-innovation`.
2. Add the principles the profile proposes to `principles` in the Charter, when the team
   agrees.
3. Put the gates of the lifecycle as milestones into `gantt.md`.
4. In each phase, use the modules listed for it in `lifecycle.json`.
