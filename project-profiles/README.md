# Project Profiles

> Česky: [README.cs.md](README.cs.md) — convenience translation; **this English file takes precedence**.

A project profile composes the combination of standards, methodologies, frameworks, approaches
and techniques a kind of project uses. It names the modules of the
[body of knowledge](../body-of-knowledge/README.md) by identifier and never copies their
content: composition instead of inheritance. A project is not bound to one methodology; an AI
project can combine, for example, ISO 21502, PRINCE2, CRISP-DM, Stage-Gate, Scrum, Lean Startup
and the techniques RACI, Pre-mortem, WBS and MoSCoW.

## Catalogue

| Profile | Version | In one sentence |
| ------- | ------- | --------------- |
| [AI Innovation Project](ai-innovation/README.md) | 1.0.0 | A new AI or data product with an uncertain value: stage gates, experiments, and a data science lifecycle in sprints |

## Project Profile and Organisation Profile

The kit has two kinds of profile. They live in different directories and are never merged.

| | Project profile | Organisation profile |
| --- | --------------- | -------------------- |
| Directory | `project-profiles/<id>/` | [`profiles/<org>/`](../profiles) |
| Answers | Which methods does this kind of project combine? | How does this organisation customize the kit? |
| Chosen | Per project, in the Charter field `project_profile` | By the organisation of the developer, at most one |
| Contains | Module identifiers, lifecycle and gates | Identity, own principles, extra initiation questions |

## Layout

```text
project-profiles/<id>/
  manifest.json    REQUIRED — the composed modules; contract: contracts/project-profile.schema.json
  README.md        REQUIRED — when to choose the profile and the role of each module
  lifecycle.json   optional — phases and decision gates; contract: contracts/project-profile-lifecycle.schema.json
```

No other file is allowed until it has its own contract. Governance and roles are not part of a
profile yet: the roles of a project are named in its Charter, and their assignment is the
output of the technique [RACI](../body-of-knowledge/techniques/raci/instructions.md).

### manifest.json

- `id` is the name of the directory; `version` is semantic and independent of the kit.
- `standards`, `methodologies`, `frameworks`, `approaches`, `techniques` and `tools` list module
  identifiers. Each must exist in the body of knowledge with the matching `type`.
- `principles` lists [project principles](../principles/README.md) the profile proposes for the
  Charter.

### lifecycle.json

- `phases` in the order they run. Each phase has a `kitPhase` from the
  [phase vocabulary](../body-of-knowledge/README.md#phases) and lists the modules of the
  profile it uses.
- `gates` close a phase (`after`). Each names the role that decides (`decidedBy`, a role of the
  Charter such as `sponsor`), the criteria, and the allowed decisions: `go`, `kill`, `hold`,
  `recycle`. A gate decision is recorded in `decisions.md`.

## Using a Profile in a Project

1. **Choose.** Name the profile in the Charter: `project_profile: <id>`. One profile per
   project.
2. **Read.** The agent reads `manifest.json`, `lifecycle.json` and the `instructions.md` of the
   documented modules; for a catalogued module it gives its `summary` and `access` and does not
   reproduce the source.
3. **Plan.** The gates of the lifecycle become milestones of `gantt.md`.
4. **Adapt openly.** Leaving out a module or a gate of the profile is allowed with an entry in
   `decisions.md`.

## Adding a Profile

1. Create `project-profiles/<id>/manifest.json` and `README.md`; add `lifecycle.json` when the
   profile has its own phases or gates.
2. Add the row to the [catalogue](#catalogue).
3. Run `uv run pytest`: it validates the files against the contracts and fails on a reference
   to a module that does not exist.
