# Body of Knowledge

> Česky: [README.cs.md](README.cs.md) — convenience translation; **this English file takes precedence**.

A catalogue of the standards, methodologies, frameworks, approaches, techniques and tools of
project management. Every item is a **module**: a directory with a machine-readable
[manifest](#manifest) that lets an AI agent find the module and decide whether to use it, and,
for documented modules, instructions for agents and people.

A project does not have to follow one methodology. A [project profile](../project-profiles/README.md)
composes the modules a project uses, by identifier, without copying them.

## Not a Copy of the Sources

The kit is a tool, not a collection of downloaded texts. Many sources (ISO standards, PRINCE2,
the PMBOK Guide, SAFe, books) are copyrighted or sold.

1. A module describes its item in the kit's own words, briefly.
2. The manifest names the owner of the source, the kind of its licence, and how to obtain it
   legally (`source`, `license`, `access`).
3. No module contains text, tables or diagrams copied from a licensed source.
4. A module whose use needs the licensed text itself stays `catalogued`: standards and official
   manuals such as ISO 21502, PRINCE2 or the PMBOK Guide. The team that uses it needs its own copy.
5. A practice that is widely described in other sources can be `documented` in the kit's own
   words, even when its defining book or article is sold (for example Stage-Gate or Lean Startup).
   Its instructions name the source in the section *Source*, and `license` still says how to
   obtain it.

The licence data is a summary for orientation. Check the current terms at the source before
you rely on them.

## Categories

| Category | Type | Question it answers |
| -------- | ---- | ------------------- |
| Standard | `standard` | Which requirements and principles should we respect? |
| Methodology | `methodology` | How exactly do we manage the project? |
| Framework | `framework` | Which structure do we use and adapt? |
| Approach | `approach` | In which way do we approach the project? |
| Technique | `technique` | How do we do a specific activity? |
| Tool | `tool` | With what do we do the activity? |

The category *tool* has no modules yet; its directory `tools/` is created with the first one.

## Module

```text
body-of-knowledge/<type directory>/<id>/
  manifest.json     REQUIRED — contract: contracts/bok-module.schema.json
  instructions.md   REQUIRED when status is documented
  templates/        optional — templates of the outputs of the module
  schemas/          optional — JSON Schemas of machine-readable outputs
  examples/         optional — worked examples with synthetic data
```

- The type directory is the plural of `type`: `standards/`, `methodologies/`, `frameworks/`,
  `approaches/`, `techniques/`, `tools/`. There is no group level in the path; the group within
  a type is the field `category`.
- `id` is the name of the directory and is unique in the whole catalogue.
- Every module has its own semantic `version`, independent of the kit. A change of the meaning
  of the module is a new major version.
- An optional directory is created only with content: no empty directories.

### Manifest

The structure is fixed by the contract [bok-module](../contracts/bok-module.schema.json). The
fields an agent uses to choose a module:

| Field | Meaning |
| ----- | ------- |
| `type`, `category` | Category of the [table above](#categories) and the group within it, e.g. `risk-management` |
| `status` | `catalogued` — manifest only; `documented` — with `instructions.md` |
| `summary` | What the item is, in the kit's own words |
| `applicablePhases` | Phases of a project where the module helps, see [Phases](#phases) |
| `approachGroups` | Groups of the [overview by management approach](#overview-by-management-approach) |
| `compatibleWith` | Modules it is known to combine with |
| `artifacts` | Per-project artifacts its output goes to, e.g. `risks.md` |
| `kitReferences` | Kit files it relies on instead of repeating them |
| `source`, `license`, `access` | Owner of the source, kind of licence, how to obtain it legally |

`license.kind` is one of `general-practice` (no single text owns it), `open` (open licence),
`free-access` (free to read, all rights reserved) and `paid` (purchase or membership).

### Instructions

`instructions.md` of a documented module has one H1 with the name of the module and these
sections, in this order: *Purpose*, *Use when*, *Do not use when*, *Inputs*, *Steps*,
*Outputs*, *Checks*, *Source*. The steps name the per-project artifacts the module reads and
writes (`project.md`, `spec.md`, `gantt.md`, `risks.md`, `decisions.md`).

### Phases

`applicablePhases` and the `kitPhase` of a profile lifecycle use one vocabulary:

| Phase | Meaning |
| ----- | ------- |
| `initiation` | Charter, mandate, governance |
| `discovery` | Understanding the problem, users and data; validating assumptions |
| `planning` | Scope, schedule, budget, priorities |
| `execution` | Delivering the result |
| `monitoring` | Measuring progress and performance, controlling changes |
| `closing` | Acceptance, handover, lessons |

## Finding a Module

An agent (or a person) chooses modules in this order:

1. The modules of the project profile named in the Charter (`project_profile`), for the current
   phase of its `lifecycle.json`.
2. Otherwise, modules whose `applicablePhases` contain the current phase and whose `category`
   matches the activity, e.g. `risk-management` for identifying risks.
3. Prefer `documented` modules; for a `catalogued` one, give its `summary` and `access`, and do
   not reproduce the source.
4. Match the words of the user against `id`, `name` and `aliases`.

## Relation to Other Parts of the Kit

| Part | Relation |
| ---- | -------- |
| [Principles](../principles/README.md) | A principle is a way of working the project commits to; a module that is also a principle (Copy & Adapt) only links to it with `kitReferences` |
| [Project profiles](../project-profiles/README.md) | Compose modules by `id`; never copy their content |
| [Agents](../agents) | The PM agent and the risk analyst find and use the modules of the profile |
| [Templates](../templates) | The output of a module goes to the per-project artifacts, e.g. Pre-mortem to `risks.md` |
| [Organisation profiles](../profiles) | Customization of the kit for one organisation; not a composition of modules |

## Catalogue

The tables are checked against the manifests by `tests/test_body_of_knowledge.py`. A new
module needs its row here.

### Standards

| Module | Status | Summary |
| ------ | ------ | ------- |
| [IPMA ICB4 – Individual Competence Baseline](standards/ipma-icb4/) | catalogued | Describes the competences people need in project, programme and portfolio management; used to assess, develop and certify them. |
| [ISO 21500](standards/iso-21500/) | catalogued | Sets out the shared terms and concepts of project, programme and portfolio management; the entry point to the ISO 2150x family. |
| [ISO 21502](standards/iso-21502/) | catalogued | Guidance on managing a single project: the practices an organisation should have in place, from pre-project activities to closing. |
| [ISO 21503](standards/iso-21503/) | catalogued | Guidance on managing a programme: a group of related projects and activities that together deliver benefits. |
| [ISO 21504](standards/iso-21504/) | catalogued | Guidance on managing a portfolio: selecting, prioritising and balancing projects and programmes against the strategy of an organisation. |
| [ISO 21505](standards/iso-21505/) | catalogued | Guidance on governing projects, programmes and portfolios: who directs, authorises and oversees them, and how accountability is set. |
| [PMBOK Guide](standards/pmbok-guide/) | catalogued | A guide to the body of knowledge of project management: performance domains, tailoring, models, methods and artefacts. A reference of knowledge, not a methodology to follow step by step. |
| [PMI – The Standard for Project Management](standards/pmi-standard-for-project-management/) | catalogued | Describes project management through principles of good practice and a system for delivering value; published together with the PMBOK Guide. |

### Methodologies

| Module | Status | Summary |
| ------ | ------ | ------- |
| [CRISP-DM](methodologies/crisp-dm/) | documented | A process model for data mining and machine learning projects: six phases from business understanding to deployment, repeated as the team learns. |
| [Crystal](methodologies/crystal/) | catalogued | A family of agile methods that adapts the way of working to the size of the team and the criticality of the system. |
| [DSDM (Agile Project Framework)](methodologies/dsdm/) | catalogued | An agile project method that fixes time, cost and quality and varies the delivered features, with timeboxes and MoSCoW prioritisation. |
| [Extreme Programming (XP)](methodologies/extreme-programming/) | catalogued | An agile method for software development built on engineering practices such as pair programming, test-driven development, continuous integration and small releases. |
| [Feature-Driven Development](methodologies/feature-driven-development/) | catalogued | An iterative development method that plans, designs and builds a system feature by feature on top of an overall domain model. |
| [PRINCE2](methodologies/prince2/) | catalogued | A process-based method for managing projects: principles, themes and processes, with management by stages and by exception and a continued business justification. |
| [PRINCE2 Agile](methodologies/prince2-agile/) | catalogued | Guidance on combining PRINCE2 governance with agile delivery such as Scrum or Kanban. |
| [Six Sigma / DMAIC](methodologies/six-sigma-dmaic/) | catalogued | A data-driven method for improving processes in five steps (Define, Measure, Analyze, Improve, Control), aimed at reducing variation and defects. |
| [TDSP (Team Data Science Process)](methodologies/tdsp/) | catalogued | A team process for delivering data science projects: lifecycle stages, roles and a standard project structure. |

### Frameworks

| Module | Status | Summary |
| ------ | ------ | ------- |
| [Cynefin](frameworks/cynefin/) | catalogued | A sense-making framework that sorts situations into domains (clear, complicated, complex, chaotic and confusion) and suggests how to act in each. |
| [Disciplined Agile](frameworks/disciplined-agile/) | catalogued | A toolkit that helps a team choose its own way of working from many options, depending on its context. |
| [LeSS (Large-Scale Scrum)](frameworks/less/) | catalogued | Scrum applied to many teams working on one product, with one Product Owner and one Product Backlog. |
| [MoP (Management of Portfolios)](frameworks/mop/) | catalogued | A framework for managing a portfolio of projects and programmes: selecting the right change and delivering it well. |
| [MSP (Managing Successful Programmes)](frameworks/msp/) | catalogued | A framework for managing programmes: groups of projects that together deliver a change and its benefits. |
| [Nexus](frameworks/nexus/) | catalogued | A framework for coordinating three to nine Scrum teams that work on one product, with an integration team. |
| [OKR (Objectives and Key Results)](frameworks/okr/) | catalogued | A goal-setting framework: a few qualitative objectives, each measured by a few quantitative key results, reviewed in short cycles. |
| [SAFe (Scaled Agile Framework)](frameworks/safe/) | catalogued | A framework for running agile delivery across many teams of a large organisation, from team to portfolio level. |
| [Scrum](frameworks/scrum/) | documented | A lightweight framework for delivering complex products in short fixed cycles (sprints) with three accountabilities, five events and three artifacts. |
| [Scrum@Scale](frameworks/scrum-at-scale/) | catalogued | A framework for scaling Scrum by connecting teams into a network of teams with a scaled product owner and scrum master cycle. |
| [Stage-Gate](frameworks/stage-gate/) | documented | A framework for developing new products in stages separated by gates, where a decision body decides go, kill, hold or recycle on the basis of agreed criteria. |

### Approaches

| Module | Status | Summary |
| ------ | ------ | ------- |
| [Agile](approaches/agile/) | catalogued | Adaptive delivery in short cycles with frequent feedback, following the values and principles of the Manifesto for Agile Software Development. |
| [Copy & Adapt](approaches/copy-and-adapt/) | catalogued | Start from a solution that already works, change only what must differ and pass the result on. The kit describes it as a project principle; this module only links to it. |
| [Design Thinking](approaches/design-thinking/) | catalogued | Finding solutions from the real needs of users: understand them, define the problem, generate ideas, prototype and test. |
| [Discovery-Driven Planning](approaches/discovery-driven-planning/) | catalogued | Planning a venture by its assumptions: state what must be true for success, test the riskiest assumptions first and replan at checkpoints. |
| [Effectuation](approaches/effectuation/) | catalogued | Starting from the means at hand (who we are, what we know, whom we know) and moving to the goals they make reachable, with affordable loss as the limit. |
| [Hybrid](approaches/hybrid/) | catalogued | Combining plan-driven and adaptive approaches in one project, for example stage-based governance over agile delivery. |
| [Kanban](approaches/kanban/) | catalogued | Optimising the flow of work: visualise it on a board, limit the work in progress and improve the flow step by step. |
| [Lean](approaches/lean/) | catalogued | Delivering the most value for the customer with the least waste, by improving the flow of work continuously. |
| [Lean Startup](approaches/lean-startup/) | documented | Validating business hypotheses by experiments: build a minimum viable product, measure what customers do, learn, and then persevere or pivot. |
| [Scrumban](approaches/scrumban/) | catalogued | Combining Scrum and Kanban: Scrum events and roles where useful, with a pull-based flow and limits on work in progress. |
| [Waterfall](approaches/waterfall/) | catalogued | Sequential delivery: requirements, design, build, test and deployment one after another, each finished before the next starts. |

### Techniques

| Module | Status | Summary |
| ------ | ------ | ------- |
| [CCPM (Critical Chain Project Management)](techniques/ccpm/) | catalogued | Scheduling by the chain of activities and shared resources, with buffers that protect the end date instead of safety time in every task. |
| [CPM (Critical Path Method)](techniques/cpm/) | catalogued | Finding the longest chain of dependent activities, which sets the shortest possible duration of the project. |
| [Delphi Method](techniques/delphi/) | catalogued | Reaching an expert estimate in anonymous rounds: experts answer, see a summary of the answers and revise until the answers converge. |
| [EVM (Earned Value Management)](techniques/evm/) | catalogued | Measuring performance by comparing planned value, earned value and actual cost, which gives schedule and cost variances and forecasts. |
| [Monte Carlo Simulation](techniques/monte-carlo/) | catalogued | Running a schedule or cost model many times with random values from estimated ranges, to get the probability of meeting a date or budget. |
| [MoSCoW Prioritisation](techniques/moscow/) | documented | Sorting requirements into Must have, Should have, Could have and Won't have this time, so that a fixed time or budget always delivers the essentials. |
| [PDCA (Plan-Do-Check-Act)](techniques/pdca/) | catalogued | A cycle of continuous improvement: plan a change, do it on a small scale, check the result and act on what was learned. |
| [PERT (Program Evaluation and Review Technique)](techniques/pert/) | catalogued | Estimating the duration of an activity from optimistic, most likely and pessimistic estimates, and the uncertainty of the whole schedule from them. |
| [Planning Poker](techniques/planning-poker/) | catalogued | Estimating effort as a team: every member shows an estimate card at the same time, the outliers explain, and the team estimates again until it agrees. |
| [Pre-mortem Analysis](techniques/pre-mortem/) | documented | The team imagines that the project has already failed and writes down why; the reasons become risks with owners and responses before the work starts. |
| [RACI Matrix](techniques/raci/) | documented | Assigning for every activity or deliverable who is Responsible, who is Accountable, who is Consulted and who is Informed. |
| [Rapid Prototyping](techniques/rapid-prototyping/) | catalogued | Building quick, cheap versions of a solution to test an idea with users or data before investing in the full build. |
| [SWOT Analysis](techniques/swot/) | catalogued | Listing internal Strengths and Weaknesses and external Opportunities and Threats, to support a strategic decision. |
| [WBS (Work Breakdown Structure)](techniques/wbs/) | documented | Breaking the whole scope of a project into a hierarchy of deliverables and work packages small enough to estimate, assign and track. |

## Overview by Management Approach

A second view of the same modules, generated from `approachGroups`. A module belongs to a group
by its manifest; there is no second copy of the content. More groups can be added.

### Agile (`agile`)

Suitable where the exact form of the result is not known at the start and the team must react
to new findings.

| Module | Type |
| ------ | ---- |
| [Crystal](methodologies/crystal/) | methodology |
| [DSDM (Agile Project Framework)](methodologies/dsdm/) | methodology |
| [Extreme Programming (XP)](methodologies/extreme-programming/) | methodology |
| [Feature-Driven Development](methodologies/feature-driven-development/) | methodology |
| [Kanban](approaches/kanban/) | approach |
| [Lean](approaches/lean/) | approach |
| [Scrum](frameworks/scrum/) | framework |
| [Scrumban](approaches/scrumban/) | approach |

### Innovative and Experimental (`innovative`)

Approaches for AI projects, research and the development of new products. Not all of them are
methodologies of project management.

| Module | Type |
| ------ | ---- |
| [CRISP-DM](methodologies/crisp-dm/) | methodology |
| [Cynefin](frameworks/cynefin/) | framework |
| [Design Thinking](approaches/design-thinking/) | approach |
| [Discovery-Driven Planning](approaches/discovery-driven-planning/) | approach |
| [Effectuation](approaches/effectuation/) | approach |
| [Lean Startup](approaches/lean-startup/) | approach |
| [Rapid Prototyping](techniques/rapid-prototyping/) | technique |
| [TDSP (Team Data Science Process)](methodologies/tdsp/) | methodology |

## Adding a Module

1. Create `<type directory>/<id>/manifest.json` with `status: catalogued` and version `0.1.0`.
2. Write the `summary` in your own words and fill in `source`, `license` and `access`.
3. Add its row to the [catalogue](#catalogue), and to the overview for each of its
   `approachGroups`.
4. To document it, write `instructions.md` with the sections above, change `status` to
   `documented`, and raise the version.
5. Run `uv run pytest`.
