# What Is a Project Charter?

> Česky: [project-charter.cs.md](project-charter.cs.md)

A Project Charter is **one page that says why the project exists, who is accountable for it, and
where its limits are**. It is written before the plan, and the Sponsor approves it.

![A contract and a sponsor lead to one page with the goal, scope, limits, success criteria, people, and basis; only after its approval follow the specification, plan, risks, and tasks](images/project-charter.en.svg)

## What It Says

| Question | Section | What to write | Example |
| -------- | ------- | ------------- | ------- |
| **Why** | Goal | The desired state in one sentence | Heating and lights controlled from one place before the family moves in |
| **What** | Scope | What is delivered, and what is **not** | Gateway, sensors, and training; not furniture |
| **Limits** | Constraints | Budget, deadline, regulation, people, technology | 12,000 EUR, finished by 30 June |
| **Success** | Success criteria | How it will be measured that the goal was met | Every room reaches the set temperature within 60 minutes |
| **Who** | Stakeholders | The Sponsor, exactly one Project Manager, and everyone else involved | Sponsor John Doe, Project Manager Jane Doe |
| **Basis** | Source authority | The contract or decision the project stands on | Installation contract of 10 April |

## Why It Is Worth One Page

- **Everybody means the same thing.** Different ideas of the result come out before money is spent.
- **It is clear who decides.** One named person manages the project, one authorises it.
- **There is something to refuse by.** A request outside the scope is a change, not a favour.
- **An AI agent knows its limits.** It derives the plan and tasks from an approved text, not from guesses.

## What It Is Not

| Document | Answers | Relation to the Charter |
| -------- | ------- | ----------------------- |
| Contract | What the parties owe each other | The Charter refers to it and does not replace it |
| **Charter** | May we, who is accountable, where are the limits | |
| [Specification](../templates/project/specification.md) | What exactly, and when is it done | Must stay inside the Charter |
| Plan | When and in what order | Derived from the specification |
| Tasks | Who does what | Derived from the plan |

## How It Comes to Be

1. **Draft** (`status: draft`): the Project Manager or an AI agent writes it from the contract or
   mandate. What is not known is marked `<<TO FILL>>`, never guessed.
2. **Approval:** the Sponsor reads it and agrees.
3. **In force** (`status: active`): the gate opens and planning may start.
4. **Change:** rare, and only with the Sponsor. Details change in the specification.

A project already running writes its Charter retroactively from the existing contract — see
[Gradual adoption](../workflows/gradual-adoption.md).

## Next

- [Template with complete examples](../templates/project/charter.md)
- [Project initiation](../workflows/project-initiation.md), the procedure step by step
