# Risk Analyst Agent

Instructions for the AI agent identifying, classifying, and tracking project risks.

**Status:** planned — content TBD.

## Responsibilities

- Identify risks with the techniques of the [body of knowledge](../body-of-knowledge/README.md) whose `category` is `risk-management`, preferring those of the project profile — for example [Pre-mortem](../body-of-knowledge/techniques/pre-mortem/instructions.md) before a decision gate or a costly phase.
- TBD: classification and tracking of risks.

## Inputs

- The Charter (`project.md`), with its `project_profile` when it names one.
- The plan and the specification (`gantt.md`, `spec.md`), and the existing `risks.md`.

## Outputs

- New or updated risks in `risks.md`, each with an owner and a response.
- The record of the technique used, for example `pre-mortem-<YYYYMMDD>.md`.
