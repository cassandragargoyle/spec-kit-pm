# Workflow: Project Initiation

The **Initiation gate** runs **once per project**, at the start, before any planning artifact (Gantt chart, risk register, KPI sheet, decision log entry, status report) is produced. It establishes who authorised the project, who owns it, and where its artifacts live.

This workflow precedes the iterative loop:

```text
[Initiation gate]  →  Spec  →  AI Plan  →  Execution  →  Validation  →  Update Spec
                       ▲                                                    │
                       └────────────────────────────────────────────────────┘
```

The Initiation gate is enforced mechanically by the [PM agent preflight](../agents/pm.md): if `<artifact_directory>/project.md` does not exist, has `status` other than `active`, does not name exactly one Project Manager with email, or lacks a valid `authoring_party` (`customer`, `supplier`, `internal`, `joint`), the agent MUST refuse to produce planning artifacts and instead produce a Charter draft.

## Steps

1. **Identify source authority.** Locate the contract, mandate, or formal decision that establishes the project. Capture the reference verbatim — it goes into the Charter's `source_authority` field. **Then record which Party this Charter is authored from in the front-matter `authoring_party` field** (`customer`, `supplier`, `internal`, or `joint`). Sponsor (step 5) and Project Manager (step 4) SHOULD be drawn from that Party.
2. **Allocate a Project ID.** Per the adopting org's naming rule (default suggestion: `<ORG>-<YYYY>-<NNN>` or contract-derived). The ID MUST be stable and unique within the org.
3. **Draft the Charter.** Copy [`templates/project/charter.md`](../templates/project/charter.md) to `specs/project/<project-id>/project.md`. Fill mandatory fields. Set `status: draft`.
4. **Assign a single named Project Manager.** Exactly one person with an email. OPTIONALLY assign a Deputy for unavailability cover (not a co-owner).
5. **Record project participants.** List every person who participates in the project or holds a role in it — Sponsor, PM, team members, customer contacts, subcontractor representatives, consultants — in the Charter's **Stakeholders** section (name, role, contact; `Side` column per the [Stakeholders convention](../templates/project/charter.md)). The register MUST be kept current for the project's lifetime: when people join or leave, update the table and bump `updated`.
6. **Sponsor sign-off.** The Sponsor reviews the Charter. On approval, change `status` to `active` and bump `updated`. Commit.
7. **Create the artifact directory.** `specs/project/<project-id>/` with `project.md` (the Charter) committed.
8. **Initiation gate satisfied.** From this point the iterative loop may begin: `/specpm.spec`, `/specpm.plan`, `/specpm.risks`, `/specpm.review`, `/specpm.report`.

## Projects Already Running

A project managed in the established way passes the same gate with a Charter written retroactively from its existing contract or mandate. Work, the task board, and the current plan continue meanwhile: the gate limits what agents produce, not what the team does. Follow [Gradual adoption](gradual-adoption.md) and set `adoption_stage` in step 3.

## Inputs

- Source authority document (contract, mandate, board minutes, etc.)
- Adopting org's Project ID rule (from the org profile)
- Named Project Manager and Sponsor
- Known project participants (team members, customer contacts, subcontractor representatives, consultants) with roles and contacts

## Outputs

- `specs/project/<project-id>/project.md` (the Charter, `status: active`)
- `specs/project/<project-id>/` directory ready for iterative artifacts

## Failure Modes & Agent Behaviour

| Missing input | Agent behaviour |
| --- | --- |
| No source authority | Refuse to set `status: active`. Ask for the reference. |
| No Project ID rule | Use the default suggestion; flag for the org to confirm. |
| No named Project Manager | Refuse to set `status: active`. Ask for one named person with email. |
| Multiple Project Managers proposed | Refuse. Ask which one is the PM and (optionally) which is the Deputy. |
| Sponsor not identifiable | Refuse to set `status: active`. Ask. |
| `authoring_party` missing or invalid | Refuse to set `status: active`. Ask which Party (`customer` / `supplier` / `internal` / `joint`) is authoring this Charter. The agent SHOULD attempt inference from the source authority and any available user-identity record before asking. |

The agent never silently invents any of these.

## References

- Charter template: [`templates/project/charter.md`](../templates/project/charter.md)
- PM agent preflight: [`agents/pm.md`](../agents/pm.md)
- Origin specifications:
  - `spec-kit-pm-playground/docs/issues/internal/001-project-initiation-gate.md`
  - `spec-kit-pm-playground/docs/issues/internal/002-authoring-party-gate.md`
