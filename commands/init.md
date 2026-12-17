# Command: `/specpm.init`

Agent-agnostic specification of the project-initiation command. Agent
bundles (Claude Code skill, GitHub Copilot prompt, Gemini command, …) are
**adapters** of this specification — they translate it into the host
agent's command format but MUST NOT change the procedure, the gate rules,
or the outputs. `specpm init` generates these adapters; hand-authored ones
MUST link back to this file.

## Intent

Interactively initiate a new managed project: gather context, allocate the
project identity, produce a Project Charter draft, and prepare the artifact
directory — i.e. drive the [project-initiation workflow](../workflows/project-initiation.md)
as a conversation with the requesting user.

## Inputs (gathered interactively)

Ask one question at a time. Skip any question whose answer is already
unambiguous from provided source documents — propose the extracted value
for confirmation instead.

1. **Source documents** — contract, specification, offer, plan. If
   provided, read them first and extract: project name, parties, subject,
   deadlines, project identity. Propose answers to the remaining questions
   from them.
2. **Project name** and **Project ID** — ID per the adopting org's rule
   (org profile); default suggestion `<ORG>-<YYYY>-<NNN>` or
   contract-derived.
3. **Authoring party** — run the
   [authoring-party inference](../agents/pm.md#authoring-party-inference)
   before asking.
4. **Project Manager** — exactly one named person with an email.
5. **Sponsor** — person or entity authorising the work.
6. **Participants** — every other person known to participate in the
   project or hold a role in it (team members, customer contacts,
   subcontractor representatives, consultants), each with role and
   contact (email and/or phone). Recorded in the Charter's Stakeholders
   section per the
   [Stakeholders convention](../templates/project/charter.md). An empty
   answer is legal at initiation — the register is then just Sponsor and
   PM — but the section MUST be kept current as people join or leave.
7. **Running project** — ask whether the project is already under way. If
   so, propose `adoption_stage: anchored`, ask where the task board and the
   current plan are, and follow
   [Gradual adoption](../workflows/gradual-adoption.md).
8. **Principles** — when the request names any, in whatever words,
   process them by
   [Asking for principles](../principles/README.md#asking-for-principles),
   including an earlier project given as the original. Otherwise offer
   those of the catalogue whose *Use when* fits, with the reason. None is
   a valid answer.
9. **Project profile** — when the request describes the kind of project
   or names methods (for example "an AI project with Scrum and stage
   gates"), propose the fitting profile of
   [Project profiles](../project-profiles/README.md) with the reason, and
   the principles it proposes. None is a valid answer.

## Procedure

1. Gather inputs (above).
2. Create the artifact directory (org profile may override the default
   `specs/project/<project-id>/`).
3. Instantiate the Charter from
   [`templates/project/charter.md`](../templates/project/charter.md) as
   `<artifact_directory>/project.md` with `status: draft`; mark every
   missing field `<<TO FILL>>`.
4. Copy provided source documents into the artifact directory (a
   `documents/` subdirectory is RECOMMENDED; it is an extension of, not a
   replacement for, the required layout). Produce a Markdown conversion
   alongside each binary document so agents can read it.
5. For each chosen principle create its record in
   `<artifact_directory>/principles/<id>.md`.
6. Run org-profile extensions, if the adopting org's profile
   (`profiles/<org>/`) defines additional initiation questions, fields, or
   registries.
7. Report the result: created files, and the open items still blocking the
   Initiation gate (`status: active` requires a named PM, Sponsor, and
   source authority — see the
   [PM agent preflight](../agents/pm.md#preflight-initiation-gate)).

## Outputs

- `<artifact_directory>/project.md` — Charter, `status: draft` (or
  `active` when the gate inputs are complete and the Sponsor approved)
- Copied source documents with Markdown conversions (when provided)
- A summary of open gate items

## Failure Modes

The command inherits the failure-mode table of the
[project-initiation workflow](../workflows/project-initiation.md): it never
invents a Project ID, PM, Sponsor, source authority, or authoring party.

## Adapter Notes

- The adapter exposes this command under the host agent's native
  convention (e.g. a Claude Code skill, a Copilot prompt file). One adapter
  file per agent.
- Display language of the conversation follows the developer's
  `Display Language` setting ([`CLAUDE.md`](../CLAUDE.md) →
  *Per-developer Display Language*); everything persisted stays English
  unless the adopting org rules otherwise for source-document conversions.
- Org-specific behaviour belongs in the org profile or the adapter — never
  in this specification.
