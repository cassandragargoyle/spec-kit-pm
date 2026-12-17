# Lean Startup

## Purpose

Find out early and cheaply whether an idea works. Instead of building the full solution on a
belief, the team states its assumptions as hypotheses, builds the smallest thing that tests the
riskiest one, measures what real users do, and decides to persevere or pivot.

## Use when

- It is not known whether users want the result, or whether they will use it
- The project can reach real users or customers early
- A failed experiment costs much less than a failed full build

## Do not use when

- The result is mandated (for example by law or a contract) and its use is not in question
- No real user can be reached before the full delivery
- A failure of an experiment would cause real harm (safety, money of customers)

## Inputs

- The Charter (`project.md`): goal and success criteria
- What is known about users and customers
- A budget and time box for experiments agreed with the sponsor

## Steps

1. **State the hypotheses.** Write what must be true for the project to succeed: who has the
   problem, that they want this solution, that they will pay or use it. Record them in
   `spec.md`.
2. **Pick the riskiest.** Order the hypotheses by how likely they are wrong and how much depends
   on them. Start with the first one.
3. **Build** the smallest test of it: a minimum viable product, a prototype, a landing page, or
   a manual service behind a simple interface.
4. **Measure** with a metric agreed before the test, and a threshold that counts as success.
   Prefer what people do over what they say.
5. **Learn and decide.** Compare the result with the threshold and decide:
   - **persevere** — the hypothesis holds; test the next one,
   - **pivot** — change one element of the idea (users, problem, solution, channel) and test
     again,
   - **stop** — no pivot is worth testing.
6. **Record** each experiment (hypothesis, test, metric, threshold, result, decision) in
   `decisions.md`, and update `spec.md` and `risks.md`.

## Outputs

- Hypotheses with their order in `spec.md`
- One record per experiment in `decisions.md`
- An updated `spec.md` and `risks.md` after each experiment

## Checks

- The metric and the threshold were written before the test ran
- Each experiment ends with a decision: persevere, pivot or stop
- The riskiest hypothesis was tested first
- The full build starts only after the key hypotheses held

## Source

The approach was described by Eric Ries in *The Lean Startup*. Its loop of building, measuring
and learning is widely described; this text is the kit's own description. See
[manifest.json](manifest.json) for the source and how to obtain it.
