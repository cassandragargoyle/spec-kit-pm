# spec-kit-pm

> Česky: [README.cs.md](README.cs.md) — convenience translation; **this English file is the source of truth**.

**AI-native project management specification kit for defining context, decisions, workflows, and validation in modern projects.**

> **Part of [Portunix](https://github.com/cassandragargoyle/portunix), usable without it.** This repository holds the templates, data contracts, agent instructions, and workflows. Install them with the `specpm` CLI from this repository, or with `portunix specpm` if you use Portunix — see [Get Started](#1-install-the-kit-and-create-a-project). Optional [reference scripts](scripts/README.md) support individual templates.
>
> **Status:** early stage. The repository structure (templates, agents, workflows, profiles, examples) is in place as skeletons — concrete templates and agent prompts are still to be filled in. See [Roadmap](#roadmap).

---

## Overview

**spec-kit-pm** is a lightweight, extensible framework for managing projects through **structured specifications instead of ad-hoc task management**.

It is designed for the AI era, where:

* AI generates plans, tasks, and code
* Humans focus on **context, decisions, and validation**
* Projects are driven by **specs, not tickets**

It also supports projects run in the established way, with a charter, a task board, and meeting minutes, and lets them [move to specs step by step](#already-running-a-project-the-classical-way).

---

## What is Spec-Driven Project Management?

Spec-Driven Project Management flips the script on traditional project
management. For decades, the task board has been king — charters,
specifications, and meeting minutes were scaffolding we built and then set
aside once the tickets were written. Spec-Driven Project Management changes
this: **the specification becomes executable**. The Project Charter, the
project spec, and the decision log directly generate the plan, the risk
register, the KPIs, and the status reports — rather than merely informing
them.

The division of labour is explicit:

* **AI agents** read the specifications and produce the derived artifacts —
  plans (Gantt), risk registers, reports, reviews — and keep them
  consistent as the spec evolves.
* **Humans** own what AI must not invent: the context (why the project
  exists), the decisions (what trade-offs are acceptable), and the
  validation (whether the result is actually right).

When reality changes, you update the spec — not a hundred tickets — and
regenerate the downstream artifacts. The Charter's Initiation gate keeps
the whole chain anchored to a real mandate: no spec, no plan.

New to Charters? See [what a Project Charter is](docs/project-charter.md), with a picture and an example.

This is not a software-only idea. Outside software, project management has
always been document-driven: contracts, charters, and bills of quantities
were the binding source from which plans were derived — the project
charter and initiation documentation of the established methodologies.
Ticket-first management is a recent import from
software culture, and its known failure mode is a board that drifts away
from the contract. For hardware and service deliveries, spec-driven PM is
therefore a return to that tradition with one change: AI keeps the derived
artifacts consistent with the specification. Mind the limit, though — in
non-software projects "executable" means the spec generates the
*management* artifacts; the delivery itself remains physical work,
validated by humans through acceptance records.

---

## Already Running a Project the Classical Way?

You do not have to change the method to start. Charters, specifications,
task boards, and meeting minutes have proven themselves for decades, and
the kit supports them as they are. Keep your board and your meetings, add
the kit next to them, and move on only when the next step pays off:

| Stage | Who leads | What you gain |
| ----- | --------- | ------------- |
| 1. `anchored` | Your task board | A confirmed mandate, usable minutes, registered sources |
| 2. `traceable` | Your task board | Every open task and decision has a known reason |
| 3. `spec-led` | The specification | Changes start in one place; AI proposes board updates |
| 4. `spec-driven` | The specification | Plan, risks, and reports are generated |

* **Nothing stops and nothing is migrated in bulk.** The Charter is written
  from the contract you already have.
* **You may stop at any stage.** For a delivery of hardware or services,
  `traceable` is often the right place to stay.

The whole procedure is in [Gradual adoption](workflows/gradual-adoption.md), with templates for [minutes](templates/meetings/minutes.md) and the [task board](templates/tasks/task-board.md).

---

## Core Principles

* **Context over tasks**
  Define *why* and *what*, not just *what to do*

* **Spec-driven execution**
  Every project artifact starts from a structured specification

* **AI-first workflows**
  AI agents generate plans, summaries, risks, and validation

* **Decision traceability**
  All key decisions are recorded and auditable

* **Asynchronous collaboration**
  Minimize meetings, maximize clarity

---

## What’s Included

* **Templates**

  * [Project Charter](templates/project/charter.md) and [project spec](templates/project/specification.md)
  * Roadmap
  * Risk register
  * [Decision log](templates/decisions/decision-log.md) (ADR-like)
  * Meeting minutes
  * Task board convention — for the tool you already use
  * Source register — permanent codes for the documents decisions stand on
  * Instruction registry — permanent identifiers of methodology rules
  * KPI / success metrics

* **[Project principles](principles/README.md)**

  * Ways of working a project commits to, with steps, checks, and a record
  * [Copy & Adapt](principles/copy-and-adapt.md) (draft) — Identify → Copy → Adapt → Validate → Standardize
  * [AI-Dominant Project](principles/ai-dominant.md) (draft) — Frame → Data → Prove → Build → Introduce → Operate
  * Ask for them in plain words when starting a project: *“an AI project, and Copy & Adapt, because a similar one was delivered in …”*

* **[Body of knowledge](body-of-knowledge/README.md) and [project profiles](project-profiles/README.md)**

  * A catalogue of standards, methodologies, frameworks, approaches and techniques of project management, one module per item with a machine-readable manifest
  * Own short descriptions only: licensed sources (ISO, PRINCE2, PMBOK, …) are named with their licence and how to obtain them, never copied
  * Project profiles compose modules by identifier — for example [AI Innovation Project](project-profiles/ai-innovation/README.md): ISO 21502 + PRINCE2 + CRISP-DM + Stage-Gate + Scrum + Lean Startup + RACI, Pre-mortem, WBS, MoSCoW

* **AI Agent Instructions**

  * PM agent
  * Reviewer agent
  * Risk analyst agent
  * Reporting agent

* **Workflows**

  * Spec → Plan → Execution → Validation
  * Gradual adoption for projects already running
  * AI-assisted task generation
  * Continuous reporting

* **Data contracts**

  * [JSON Schemas](contracts/README.md) of the files agents, scripts, and Portunix exchange

* **Reference scripts (optional)**

  * [Tools](scripts/README.md) for sources, correspondence, and methodology rules

* **Organisation profiles (optional)**

  * Company-specific customization
  * Industry-specific extensions

---

## Repository Structure

```text
spec-kit-pm/
  templates/
    project/
    roadmap/
    risks/
    decisions/
    kpi/
    meetings/
    tasks/
    sources/
    methodology/
  principles/
  body-of-knowledge/
  project-profiles/
  contracts/
  agents/
    pm.md
    reviewer.md
    risk-analyst.md
    reporter.md
  workflows/
    spec-to-plan.md
    execution-loop.md
  profiles/
    example-company/
  examples/
  scripts/
    python/
  src/
    specify_cli/
  tests/
  docs/
    adr/
```

---

## Get Started

### 1. Install the kit and create a project

There are two ways. Pick one per project, do not combine them.

| | Option A: `specpm` | Option B: `portunix specpm` |
| --- | ------------------ | --------------------------- |
| For whom | Everyone | [Portunix](https://github.com/cassandragargoyle/portunix) users: nothing else to install |
| Needs | Python 3.11+, [uv](https://docs.astral.sh/uv/) | Portunix |
| Agents | Claude Code, GitHub Copilot, Gemini CLI | Claude Code |
| Kit is copied to | `.pm-spec/` | `.specpm/` |
| First command in the agent | `/specpm-init` (Copilot `/specpm.init`, Gemini `/specpm:init`) | `/specpm.init` |

#### Option A: `specpm` (general)

```bash
uv tool install specpm-cli
specpm init my-project --integration claude
cd my-project
```

> **Work in progress:** `specpm-cli` is not published on PyPI yet, so the first command does not work for now. Until then, install it from GitHub: `uv tool install specpm-cli --from git+https://github.com/CassandraGargoyle/spec-kit-pm.git`

For Copilot or Gemini use `--integration copilot` or `--integration gemini`. `specpm check` shows what is available.

#### Option B: `portunix specpm` (for Portunix users)

```bash
portunix specpm init my-project --integration claude
cd my-project
```

It also prepares an empty Charter draft in `specs/project/my-project/`. `portunix specpm check` shows the state of the project. If you do not have Portunix yet, see its [Quick Install](https://github.com/cassandragargoyle/portunix#quick-install).

#### Next

Start your agent in the project, run the first command from the table, and continue with [step 2](#2-initiate-the-project-initiation-gate).

To add the kit to an existing repository, run `init .` inside it instead of `init my-project`. Option A keeps existing files unless you add `--force`. Option B replaces existing `/specpm.*` commands in `.claude/commands/` and appends one line to `CLAUDE.md`.

#### Special cases

* **Without installing (A):** `uvx --from git+https://github.com/CassandraGargoyle/spec-kit-pm.git specpm init my-project --integration claude`
* **From a checkout of the kit (A):** `uv tool install --editable .` in its root; changes in the source take effect at once
* **As a git submodule (A)**, to pin and sync the kit: `git submodule add https://github.com/CassandraGargoyle/spec-kit-pm.git .pm-spec`, then `specpm init . --integration claude`; the submodule itself is never changed
* **Offline (A):** build the package with `uv build` and install the resulting wheel; it contains the whole kit. Its dependencies must come from your internal package index.
* **Offline or from a fork (B):** `portunix specpm init my-project --integration claude --source <absolute path to the kit>`
* **By hand:** copy `templates/`, `principles/`, `body-of-knowledge/`, `project-profiles/`, `contracts/`, `agents/`, `commands/`, and `workflows/` to `.pm-spec/` and write the adapter according to [`commands/README.md`](commands/README.md)

---

### 2. Initiate the project (Initiation gate)

Every project MUST pass the **Initiation gate** before any planning artifact is produced. The gate produces a [Project Charter](templates/project/charter.md) at `specs/project/<project-id>/project.md` that records the source authority, a single named Project Manager, the Sponsor, and the artifact directory.

Use **`/specpm.init`** to draft the Charter against [`templates/project/charter.md`](templates/project/charter.md). The agent will refuse to skip this step — see [`agents/pm.md`](agents/pm.md) (preflight) and the [project-initiation workflow](workflows/project-initiation.md).

```text
/specpm.init Initiate project from contract examples/contracts/smart-home-installation-contract.md. Project Manager: Jane Doe <jane@acme.example>. Sponsor: Acme VP of Operations.
```

**Reduce friction (optional):** Before initiating, populate a personal `CLAUDE.local.md` *Identity* block (`Name`, `Email`, `Organisation`) and — if your organisation has customised the kit — a per-org `profiles/<your-org>/identity.yml`. The Initiation gate will then auto-propose `authoring_party`, `project_manager`, and (when an org profile is loaded) `sponsor` instead of asking you. See [`CLAUDE.md`](CLAUDE.md) → *Per-developer Identity* and [`profiles/example-company/identity.yml`](profiles/example-company/identity.yml) for the schemas. The file `CLAUDE.local.md` is gitignored — never committed.

Result: `specs/project/<project-id>/project.md` with `status: active`. Only then may the iterative loop begin.

---

### 3. Establish project context

Use the **`/specpm.spec`** command in your AI agent to draft the project specification — context, goals, scope, constraints, success criteria. Focus on **why** and **what**, not on tasks.

```text
/specpm.spec Build a customer onboarding workflow for a B2B SaaS product. Primary goal is to cut time-to-first-value from 14 days to under 3 days. Constraints: must integrate with existing Salesforce CRM and HubSpot.
```

---

### 4. Generate the plan

Use **`/specpm.plan`** to turn the spec into an actionable plan — tasks, milestones, dependencies, owners.

```text
/specpm.plan
```

---

### 5. Identify risks and decisions

Use **`/specpm.risks`** to produce a risk register and **`/specpm.decisions`** to log architecture / approach decisions in ADR style.

```text
/specpm.risks
/specpm.decisions
```

---

### 6. Review

Use **`/specpm.review`** to have the reviewer agent check Charter, spec, plan, and risks for completeness, consistency, and unstated assumptions.

```text
/specpm.review
```

---

### 7. Report and iterate

Use **`/specpm.report`** to generate stakeholder-ready progress reports, then loop:

```text
[Initiation gate]  →  Spec  →  AI Plan  →  Execution  →  Validation  →  Update Spec
                       ▲                                                    │
                       └────────────────────────────────────────────────────┘
```

`Initiation` runs **once per project**; the iterative loop runs many times within an initiated project.

---

## Body of Knowledge and Project Profiles

A project does not have to follow one methodology. The [body of knowledge](body-of-knowledge/README.md) catalogues the methods a project chooses from; a [project profile](project-profiles/README.md) composes the combination one kind of project uses, and the Charter names it in `project_profile`. The PM agent then plans the gates of the profile and uses the instructions of its modules.

The kit does not copy licensed sources: a module describes its item in the kit's own words and says where and how to obtain the source.

---

## Organisation Profiles (Company Customization)

An organisation profile is not a project profile: it customizes the kit for one organisation, while a project profile composes methods for one kind of project.

You can extend **spec-kit-pm** with company-specific profiles:

```text
profiles/
  infinite-solution/
    terminology.md
    roles.md
    approval-process.md
    kpi-model.md
    ai-policy.md
```

Use profiles to define:

* company terminology
* roles & responsibilities
* approval workflows
* KPI definitions
* AI usage policies

---

## Upstream & Fork Model

Recommended setup:

```text
CassandraGargoyle/spec-kit-pm   # upstream (core)
InfiniteSolution/spec-kit-pm    # company fork
```

Keep your fork updated:

```bash
git remote add upstream https://github.com/CassandraGargoyle/spec-kit-pm.git
git fetch upstream
git rebase upstream/main
```

After forking, copy [`profiles/example-company/identity.yml`](profiles/example-company/identity.yml) to `profiles/<your-org>/identity.yml` and edit it to register your organisation's legal-name aliases, default authoring party, and default sponsor. The PM agent's authoring-party inference reads this file (see [`agents/pm.md`](agents/pm.md) → *Authoring-party inference*) and uses it to fill Charter fields automatically when a developer's `CLAUDE.local.md` *Identity* block matches.

---

## How It Fits in AI Projects

Traditional PM:

* task management
* manual planning
* meetings

spec-kit-pm:

* context definition
* AI-generated plans
* decision governance

The PM becomes a **context architect and decision maker**

### What Happens to Established PM Methodologies?

They get **compiled, not discarded**. The current methodologies bundle two
different things:

* **Governance invariants** — mandate, a single named accountable person,
  scope, change control, risk ownership, acceptance. These are rooted in
  contract law, money, and human accountability, and AI does not change
  them: a signature on an acceptance record or liability for a budget
  cannot be delegated to a model. The kit's Charter and Initiation gate
  are exactly these invariants — the classical project charter made
  machine-enforceable.
* **Process machinery** — phases, ceremonies, reporting cadences,
  documents-as-paperwork. This layer existed only because synthesis was
  expensive: assembling a plan took days, a status report half a day.
  When AI generates plans, risk registers, and reports in minutes, the
  machinery loses its reason to exist — and with it the PM as a document
  factory.

In practice: baselines give way to continuous re-planning (the plan is
regenerated whenever the spec changes; change management collapses into a
spec edit plus a decision-log entry), the PM shifts from task dispatcher
to context architect, decision maker, and validator, and methodologies
shrink to a small set of enforceable gates — everything else is generated.
This is a direction, not an entry condition: a running project gets there
[stage by stage](#already-running-a-project-the-classical-way).

One honest caveat: physical deliveries (hardware, services, construction)
keep human pace — suppliers, regulation, customer acceptance — so the
classical layer survives longest there. In pure software projects, where
execution itself becomes agentic, project management and development
converge into a single loop: spec → generate → validate.

---

## Example Workflow

```text
0. Initiation gate — Charter signed off (once per project)
1. Define project spec
2. AI generates:
   - plan
   - risks
   - tasks
3. Team executes
4. AI reports progress
5. Update spec → loop back to 1
```

---

## Non-Goals

* ❌ Not a task management tool
* ❌ Not a replacement for Jira / Azure DevOps
* ❌ Not a rigid methodology

It is a **specification layer above your tools**.

---

## Roadmap

* [x] Templates: project spec, decision log
* [ ] Templates: risk register, KPIs
* [ ] Initial AI agent instructions (PM, reviewer)
* [ ] Publish `specpm-cli` on PyPI
* [x] `portunix specpm` subcommand in [Portunix](https://github.com/cassandragargoyle/portunix) — `init` / `check` / `version` actions (see [Get Started](#get-started))
* [ ] Slash-command bundles (`/specpm.spec`, `/specpm.plan`, `/specpm.risks`, `/specpm.review`, `/specpm.report`) for Claude Code, Copilot, and other agents
* [ ] AI-native validation pipelines
* [ ] Integration with [github/spec-kit](https://github.com/github/spec-kit) (dev companion)
* [ ] Multi-agent orchestration
* [ ] Synapse integration

---

## Contributing

Contributions are welcome:

* new templates
* improved workflows
* AI agent roles
* real-world examples

---

## License

[MIT](LICENSE) © 2026 CassandraGargoyle Team

---

## Vision

> Replace task-driven project management with **context-driven, AI-orchestrated execution**.
