# Project Charter — Specification & Template

## Convention

Every project managed with `spec-kit-pm` MUST have a **Project Charter** at `specs/project/<project-id>/project.md` before any planning artifact (Gantt, risks, KPIs, decisions, status reports) is produced for it. The Charter is the canonical record of:

- who authorised the project (Sponsor, source authority),
- who is accountable for it (a single named Project Manager),
- what is in and out of scope,
- what success looks like.

For an introduction with a picture see [What is a Project Charter](../../docs/project-charter.md).

The Charter is the **Initiation gate** for every project. It is enforced by the [PM agent preflight](../../agents/pm.md) and produced as the first step of the [project-initiation workflow](../../workflows/project-initiation.md).

**Why YAML front-matter + Markdown body:**

- Front-matter is mechanically parseable — agents and tooling can validate the gate (`status`, `project_manager`) without reading prose.
- Body holds narrative (goal, scope, constraints, success criteria) for human reading.

## Required Front-matter Fields

| Field | Required | Format | Notes |
| ----- | -------- | ------ | ----- |
| `project_id` | yes | string | Stable, unique within the adopting org. Format not prescribed by the kit. Default suggestion: `<ORG>-<YYYY>-<NNN>` or contract-derived (e.g. `ACME-2026-001`, `CONTRACT-Q4-12345`). |
| `title` | yes | string | Human-readable project title. |
| `status` | yes | enum | One of `draft`, `active`, `paused`, `closed`. The PM agent preflight only honours `active`. |
| `project_manager` | yes | object | `{ name, email }`. Exactly one named person — co-PMs are not permitted. |
| `deputy` | no | object | `{ name, email }`. Optional cover during PM unavailability; not a co-owner. |
| `sponsor` | yes | string | Person or entity authorising the work. |
| `source_authority` | yes | string | Reference to contract, mandate, or formal decision establishing the project. |
| `authoring_party` | yes | enum | One of `customer`, `supplier`, `internal`, `joint`. Identifies which side of the `source_authority` is authoring this Charter. For single-organisation projects (no counterparty) use `internal`. |
| `adoption_stage` | no | enum | One of `anchored`, `traceable`, `spec-led`, `spec-driven`; default `spec-driven`. Says whether the task board or the specification leads — see [Gradual adoption](../../workflows/gradual-adoption.md). |
| `principles` | no | list | Identifiers of the [project principles](../../principles/README.md) the project commits to, e.g. `[copy-and-adapt]`. |
| `project_profile` | no | string | Identifier of the [project profile](../../project-profiles/README.md) that composes the methods of the project, e.g. `ai-innovation`. One profile per project. |
| `created` | yes | ISO date | `YYYY-MM-DD`. |
| `updated` | yes | ISO date | `YYYY-MM-DD`. Bumped on every Charter edit. |
| `artifact_directory` | yes | string | Repo-relative path. By convention `specs/project/<project_id>/`. |

## Required Body Sections

Every Charter MUST contain, at minimum:

1. **Goal** — one sentence stating the desired outcome.
2. **Scope** — explicit `In scope` and `Out of scope` lists.
3. **Constraints** — budget, deadline, regulatory, personnel, technical.
4. **Success criteria** — measurable.
5. **Stakeholders** — the project's people register (see convention below).

Optional but recommended:

- **Risks summary** — top 3-5 risks (the full register lives in `risks.md`).
- **Open questions** — for sponsor sign-off.
- **Principles** — why each principle in `principles` was chosen. REQUIRED when the field is used.
- **Project profile** — why the profile in `project_profile` was chosen, and which of its modules or gates the project leaves out. REQUIRED when the field is used.
- **Specification** — link to `spec.md` when the project has a separate [specification](specification.md).
- **Existing management** — where the task board and the current plan are. REQUIRED when `adoption_stage` is `anchored` or `traceable`.

**Stakeholders convention.** The Stakeholders section is the project's **people register**: every person who participates in the project or holds a role in it MUST be listed — not only Sponsor and Project Manager, but also team members, customer contacts, subcontractor representatives, consultants, and any other named participant. Each row records at minimum name, role, and contact (email and/or phone). The table MUST be kept current as people join or leave the project; update it (and bump `updated`) whenever the cast changes.

When `authoring_party` is `customer` or `supplier`, the table MUST clearly distinguish "our Party" (the authoring Party) from the counterparty — typically by adding a `Side` column or by grouping rows by side. Sides are not limited to the two contract Parties: third parties such as subcontractors get their own side label naming the organisation, e.g. `Subcontractor (<company>)`. Sponsor and Project Manager SHOULD be drawn from the authoring Party; the kit does not enforce this mechanically, but Charters that violate the convention SHOULD be flagged for review.

## Template

Copy the block below into `specs/project/<project-id>/project.md` and fill in.

````markdown
---
project_id: <ORG>-<YYYY>-<NNN>
title: <Human-readable title>
status: draft  # draft | active | paused | closed
project_manager:
  name: <Full name>
  email: <name@example.com>
deputy:
  name: <Optional full name>
  email: <Optional name@example.com>
sponsor: <Person or entity authorising the work>
source_authority: <Contract / mandate / decision reference>
authoring_party: <internal | customer | supplier | joint>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
artifact_directory: specs/project/<project-id>/
---

# <Project Title>

## Goal

<One sentence stating the desired outcome.>

## Scope

### In scope

- <Item 1>
- <Item 2>

### Out of scope

- <Item 1>
- <Item 2>

## Constraints

- **Budget:** <amount / range / "TBD">
- **Deadline:** <YYYY-MM-DD or milestone>
- **Regulatory:** <relevant regulations / "none">
- **Personnel:** <team size, named roles, dependencies>
- **Technical:** <platform / stack / integration constraints>

## Success criteria

- <Measurable outcome 1>
- <Measurable outcome 2>

## Stakeholders

<!-- People register: list EVERY person participating in or holding a role in the project
     (Sponsor, PM, team members, customer contacts, subcontractor representatives,
     consultants). If `authoring_party` is `customer` or `supplier`, add a `Side` column
     distinguishing "our Party" (the authoring Party) from the counterparty; third parties
     such as subcontractors get their own side label, e.g. `Subcontractor (<company>)`. -->

| Side | Name | Role | Contact |
| --- | --- | --- | --- |
| <…> | <…> | <Sponsor> | <…> |
| <…> | <…> | <Project Manager> | <…> |
| <…> | <…> | <Team member / participant> | <…> |

## Open questions

- <Question pending sponsor sign-off>
````

## Rendered Examples

### Internal-side (single organisation)

```markdown
---
project_id: ACME-2026-001
title: Customer Onboarding Acceleration
status: active
project_manager:
  name: Jane Doe
  email: jane.doe@acme.example
sponsor: Acme VP of Customer Success
source_authority: 2026 OKR commitment, board minutes 2026-Q1
authoring_party: internal
created: 2026-04-15
updated: 2026-04-30
artifact_directory: specs/project/ACME-2026-001/
---

# Customer Onboarding Acceleration

## Goal

Cut time-to-first-value for new B2B customers from 14 days to under 3 days by 2026-Q4.

## Scope

### In scope

- Self-service signup flow
- Salesforce CRM integration
- HubSpot lifecycle sync

### Out of scope

- Mobile app onboarding
- Free-tier conversion

## Constraints

- **Budget:** USD 120k engineering, USD 30k tooling
- **Deadline:** 2026-09-30 (end of FY26 Q3)
- **Regulatory:** GDPR, SOC2
- **Personnel:** 2 FTE eng, 0.5 FTE design; depends on platform team for SSO
- **Technical:** must reuse existing identity provider; cannot fork the auth stack

## Success criteria

- Median onboarding time for new B2B customers ≤ 3 days (P50)
- 90 % of new accounts active within 7 days
- Zero regressions in existing self-service signup conversion rate

## Stakeholders

| Name | Role | Contact |
| --- | --- | --- |
| Acme VP of Customer Success | Sponsor | vp.cs@acme.example |
| Jane Doe | Project Manager | jane.doe@acme.example |
| Sam Builder | Engineer | sam.builder@acme.example |
| Kim Designer | Designer (0.5 FTE) | kim.designer@acme.example |
```

### Customer-side (bilateral contract)

A Charter authored by the **customer** Party of a signed installation contract. Note `authoring_party: customer` and the `Side` column in the Stakeholders table distinguishing "our Party" from the counterparty.

```markdown
---
project_id: ACME-2026-007
title: Smart Home Installation — Acceptance & Commissioning
status: active
project_manager:
  name: Pat Customer
  email: pat@homeowner.example
sponsor: John Doe (Homeowner)
source_authority: Smart Home Installation Contract, signed 2026-04-10 (Acme Smart Living ↔ John Doe)
authoring_party: customer
created: 2026-04-15
updated: 2026-04-30
artifact_directory: specs/project/ACME-2026-007/
---

# Smart Home Installation — Acceptance & Commissioning

## Goal

Take delivery of the contracted smart-home system, run acceptance tests, and sign off within 30 days of physical install.

## Scope

### In scope

- Acceptance testing of installed devices against the contracted feature list
- Verification of integration with the homeowner's existing Wi-Fi and broadband
- Final sign-off and warranty activation

### Out of scope

- Installation labour (supplier responsibility)
- Hardware procurement (supplier responsibility)
- Post-warranty servicing (separate contract)

## Constraints

- **Budget:** EUR 0 additional (covered by signed contract)
- **Deadline:** 2026-06-30 (30 days post-install)
- **Regulatory:** none beyond the contract's CE-marking attestations
- **Personnel:** 1 acceptance lead (homeowner side); supplier provides commissioning engineer
- **Technical:** must integrate with homeowner's existing network without re-cabling

## Success criteria

- All contracted devices pass acceptance tests
- Defects within the contract's tolerance band
- Warranty registration confirmed in writing by the supplier

## Stakeholders

| Side | Name | Role | Contact |
| --- | --- | --- | --- |
| Customer (our Party) | John Doe | Sponsor | john@homeowner.example |
| Customer (our Party) | Pat Customer | Project Manager | pat@homeowner.example |
| Supplier (counterparty) | Acme Smart Living | Contractor | contracts@acme-smart.example |
| Supplier (counterparty) | Alex Engineer | Commissioning lead | alex@acme-smart.example |
```

## References

- PM agent preflight (enforcement): [`agents/pm.md`](../../agents/pm.md)
- Project initiation workflow: [`workflows/project-initiation.md`](../../workflows/project-initiation.md)
- Per-project directory convention: see [`CLAUDE.md`](../../CLAUDE.md) → *Per-project artifact layout*
- Origin specifications:
  - `spec-kit-pm-playground/docs/issues/internal/001-project-initiation-gate.md`
  - `spec-kit-pm-playground/docs/issues/internal/002-authoring-party-gate.md`
