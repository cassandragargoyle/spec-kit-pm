# spec-kit-pm

> Česky: [README.cs.md](README.cs.md) — convenience translation; **this English file is the source of truth**.

**AI-native project management specification kit for defining context, decisions, workflows, and validation in modern projects.**

> **Part of [Portunix](https://github.com/cassandragargoyle/portunix).** The kit is consumed by the `portunix specpm` subcommand — the executable surface (`portunix specpm init`, `portunix specpm check`, …) lives in the Portunix repository; this repository is the source of the templates, agent instructions, and workflows the subcommand uses.
>
> **Status:** early stage. The repository structure (templates, agents, workflows, profiles, examples) is in place as skeletons — concrete templates and agent prompts are still to be filled in. See [Roadmap](#roadmap).

---

## Overview

**spec-kit-pm** is a lightweight, extensible framework for managing projects through **structured specifications instead of ad-hoc task management**.

It is designed for the AI era, where:

* AI generates plans, tasks, and code
* Humans focus on **context, decisions, and validation**
* Projects are driven by **specs, not tickets**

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

  * Project spec
  * Roadmap
  * Risk register
  * Decision log (ADR-like)
  * KPI / success metrics

* **AI Agent Instructions**

  * PM agent
  * Reviewer agent
  * Risk analyst agent
  * Reporting agent

* **Workflows**

  * Spec → Plan → Execution → Validation
  * AI-assisted task generation
  * Continuous reporting

* **Profiles (optional)**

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
```

---

## Get Started

### 1. Install Portunix (which ships `specpm`)

> **Status:** the `portunix specpm` subcommand is **planned** — see [Roadmap](#roadmap). The commands in this section are the **specified UX** that will work once the subcommand ships. Until then, use *Option 2: Manual setup* below.
>
> **Important:** there is no standalone `specpm` binary. The PM tooling is delivered exclusively as a Portunix subcommand. Templates, agent instructions, and workflows live in this repository; the executable surface lives in [Portunix](https://github.com/cassandragargoyle/portunix).

Choose your preferred installation method:

#### Option 1: Install Portunix (recommended)

Install Portunix from its official release artefacts (see the [Portunix Quick Install](https://github.com/cassandragargoyle/portunix#quick-install) section for the latest version, supported platforms, and offline / air-gapped install path). After installation, `portunix specpm` is available immediately — there is nothing extra to install for the PM tooling.

Verify:

```bash
portunix version
portunix specpm version
```

Use the tool:

```bash
# Create a new project
portunix specpm init <PROJECT_NAME>

# Or initialize inside an existing repo
portunix specpm init . --agent claude
# or
portunix specpm init --here --agent claude

# Inspect detected agents and templates
portunix specpm check
```

Upgrade by upgrading Portunix itself (follow the upgrade instructions in the Portunix README).

#### Option 2: Manual setup (works today)

While the `portunix specpm` subcommand is in development, vendor the kit directly into your repo and drive it from your AI agent:

```bash
# As a git submodule (recommended — easy upstream sync)
git submodule add https://github.com/CassandraGargoyle/spec-kit-pm.git .pm-spec

# Or shallow clone if you don't want the submodule overhead
git clone --depth 1 https://github.com/CassandraGargoyle/spec-kit-pm.git .pm-spec

# Or simply copy the templates/, agents/, and workflows/ directories into your project
```

#### Option 3: Enterprise / air-gapped installation

For environments without access to GitHub release artefacts, mirror Portunix's release bundle internally and install it from the mirror — see the Portunix README for the supported air-gapped / offline install path. There is no separate air-gapped channel for the kit; bundling Portunix bundles `specpm` with it.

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

## Profiles (Company Customization)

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

* [ ] First template set (project spec, decision log, risk register)
* [ ] Initial AI agent instructions (PM, reviewer)
* [ ] `portunix specpm` subcommand in [Portunix](https://github.com/cassandragargoyle/portunix) — `init` / `check` / `version` actions (see [Get Started](#get-started))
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
