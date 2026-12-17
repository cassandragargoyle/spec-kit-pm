# CRISP-DM

## Purpose

Give a data or machine learning project a lifecycle that fits how such work really goes: the
team learns from the data, goes back, and repeats. CRISP-DM names six phases and expects the
loops between them, so the plan shows the loops instead of hiding them.

## Use when

- The result of the project is a model, an analysis, or a data product
- It is not known at the start whether the data can deliver the expected quality
- The project needs a shared vocabulary for business people and data people

## Do not use when

- The project only builds data infrastructure (pipelines, storage) with known requirements:
  plan it as normal delivery
- The model is bought ready-made and only integrated: use the delivery approach of the project

## Inputs

- The Charter (`project.md`), especially the goal and the success criteria
- The agreed measure of quality of the model, if the project follows the principle
  [AI-Dominant Project](../../../principles/ai-dominant.md)
- Access to the data, or a description of it, and the people who know it

## Steps

1. **Business understanding.** Turn the goal of the Charter into a question the data must
   answer and into a success criterion that a business person accepts. Record the criterion in
   `spec.md`.
2. **Data understanding.** Collect a first sample, describe it, and check its quality. Record
   in `risks.md` every gap that can stop the project (missing data, legal limits, bias).
3. **Data preparation.** Select, clean and transform the data into the form the modelling
   needs. Plan this phase generously: it usually takes most of the time.
4. **Modelling.** Try several techniques, tune them, and keep a record of what was tried and why
   it was kept or dropped.
5. **Evaluation.** Check the best model against the success criterion of step 1, not only
   against technical metrics. Decide: continue to deployment, go back to an earlier phase, or
   stop. A stop or a loop back is a decision for `decisions.md`.
6. **Deployment.** Put the model into use (a report, a service, a change of a process), and
   agree monitoring and the owner of the model in operation.
7. **Plan the loops.** In `gantt.md`, plan phases 2 to 5 as repeated iterations with a fixed
   length, not as one long block. With [Scrum](../../frameworks/scrum/instructions.md), one or
   more sprints form one iteration.

## Outputs

- A success criterion of the business and a data question in `spec.md`
- Data risks in `risks.md`
- Iterations of phases 2 to 5 in `gantt.md`
- Evaluation decisions in `decisions.md`
- A deployed model with a named owner and monitoring

## Checks

- The success criterion is measurable and accepted by a named business person
- Every evaluation compares the model with that criterion
- Every loop back or stop is recorded as a decision
- The deployed model has an owner and a monitoring plan before the project closes

## Source

The phases follow the public *CRISP-DM 1.0* guide of the CRISP-DM consortium. This text is the
kit's own description. See [manifest.json](manifest.json) for the source and how to obtain it.
