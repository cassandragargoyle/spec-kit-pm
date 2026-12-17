# spec-kit-pm Development Instructions

## Project Information

- **Repository**: <https://github.com/CassandraGargoyle/spec-kit-pm>
- **Project Name**: spec-kit-pm
- **Primary Purpose**: AI-native project management specification kit — templates, AI agent instructions, and workflows for spec-driven, AI-orchestrated project execution (see [README.md](README.md))
- **Repository Type**: Documentation and specifications in Markdown, plus optional reference scripts for the templates and JSON Schema data contracts (see *Contracts* and *Scripts* below). The only application code is the `specpm` CLI (see *CLI* below).
- **Project Stage**: Early planning. The repository structure exists as skeletons; concrete templates, agent prompts, and workflows are still to be authored. Backwards compatibility is not a concern — restructure freely.
- **License**: MIT (see [LICENSE](LICENSE))
- **Distribution**: Part of the [Portunix](https://github.com/cassandragargoyle/portunix) platform. The CLI surface is the `portunix specpm` subcommand (implemented in the Portunix repo, in Go). This repository is the canonical source of the templates, agent instructions, and workflows that subcommand consumes; the `specpm` CLI in `src/` offers the same to everyone without Portunix.

## Repository Structure

```text
spec-kit-pm/
  templates/        project specs, roadmap, risks, decisions, KPIs (skeletons)
    roadmap/
      gantt.md      Gantt chart spec & template (Mermaid)
    meetings/       minutes
    tasks/          task board convention
    sources/        source register (evidence for statements and decisions)
    methodology/    instruction registry (identifiers of methodology rules)
  principles/       ways of working a project may commit to (see principles/README.md)
  body-of-knowledge/  catalogue of PM methods, one module per item (see body-of-knowledge/README.md)
  project-profiles/   compositions of modules for a kind of project (see project-profiles/README.md)
  contracts/        JSON Schemas of the data files (see Contracts)
  agents/           AI agent instructions (pm, reviewer, risk-analyst, reporter)
  workflows/        project-initiation, gradual-adoption, spec-to-plan, execution-loop
  profiles/         organisation profiles: company / industry customization (example-company/)
  examples/         worked examples
  scripts/          reference tools for the templates (see Scripts)
    python/
  src/specify_cli/  the specpm CLI (see CLI)
  tests/            tests of the CLI, scripts, and contracts
  docs/             explanations of concepts, English with a Czech translation (<name>.cs.md)
  docs/images/      illustrations, one SVG per language: <name>.<lang>.svg
  .markdownlint*.jsonc   Markdown linting configuration
```

## Conventions

### Language

All **persisted** content — Markdown, file names, commit messages, agent prompts — is always written in **English**. This is non-negotiable. Chat replies and ad-hoc team communication may be in any preferred language, but anything that ends up in the repository is English.

### Markdown

- Conform to the rules in `.markdownlint.jsonc` and `.markdownlint-cli2.jsonc`
- Lint with `markdownlint-cli2` before committing if you have it installed locally
- One H1 per file; use ATX headings (`#`, `##`, …); ordered lists use literal sequential numbering (`1.`, `2.`, `3.`) per MD029 `style: ordered`. Do **not** use the all-`1.` shorthand — the linter rejects it.
- Tables use spaces around pipes (`| Field | Value |`) per MD060.

### Diagrams

- **Gantt charts MUST be authored in Mermaid.** See [`templates/roadmap/gantt.md`](templates/roadmap/gantt.md) for the full specification, required elements, and template. Image exports from MS Project / GanttProject / spreadsheet screenshots are explicitly forbidden.
- For other diagram types prefer Mermaid (<https://mermaid.js.org/>) where it is expressive enough; fall back to PlantUML or D2 only when Mermaid cannot represent the diagram.
- Illustrations that explain a concept to people MAY be hand-made SVG in `docs/images/`, with `<title>` and `<desc>`. Translated versions change together; these are, like `README.cs.md`, an exception to the English-only rule.

### Kit file layout

- One template / agent / workflow per Markdown file
- File names use `kebab-case.md`
- A subdirectory's `.gitkeep` may be removed once a real file replaces the placeholder

### Principles

One file per project principle in `principles/`, in the format given by [principles/README.md](principles/README.md) and checked by `tests/test_principles.py`. A Czech translation `<id>.cs.md` is allowed for readers; the English file takes precedence, and the tests fail when the translation falls behind. A new principle starts as `draft` and needs a row in the catalogue.

### Body of Knowledge and Project Profiles

One module per item in `body-of-knowledge/<type directory>/<id>/`, and one profile per directory in `project-profiles/<id>/`, in the format given by [body-of-knowledge/README.md](body-of-knowledge/README.md) and [project-profiles/README.md](project-profiles/README.md) and checked by `tests/test_body_of_knowledge.py`.

- The kit is a tool, not a collection of downloaded texts: never copy text, tables, or diagrams of a licensed source. A module describes its item in the kit's own words and names the source, the licence, and how to obtain it.
- A profile composes modules by `id` and never copies their content.
- A project profile (`project-profiles/`) and an organisation profile (`profiles/`) are different things; do not mix them.
- A new module needs its row in the catalogue of `body-of-knowledge/README.md`.

### Contracts

`contracts/` holds JSON Schemas of the machine-readable artifacts — see [contracts/README.md](contracts/README.md).

- The template owns meaning and rules, the contract owns structure. Change both together.
- A machine-readable artifact without a contract is not finished.
- Contracts, templates, and examples MUST NOT contain data of a real project, customer, or person.

### Scripts

Scripts are allowed only as **reference tools for the kit's templates**.

- The template (or its schema) is normative. Every methodology MUST be usable without its script; where the two disagree, the template wins.
- A script does one job on one artifact type. Installing and checking the kit belongs to the CLI.
- Nothing organisation-specific: directories, code prefixes, and display language come from configuration or a profile.
- One subdirectory per language, as in [github/spec-kit](https://github.com/github/spec-kit): `scripts/python/`, and `scripts/bash/` or `scripts/powershell/` if they are ever needed.
- Python run through `uv`, dependencies declared in the script header (PEP 723) and repeated in the `dev` group of `pyproject.toml` for the tests; minimal dependencies, working on Linux and Windows.
- Every script MUST have automated tests in `tests/`. Run them with `uv run pytest`.
- File names use `snake_case.py`.

### CLI

`specpm` in `src/specify_cli/` is the reference implementation of the installer specified in [commands/README.md](commands/README.md). Run it with `uv run specpm`.

- `portunix specpm` is a second, independent implementation with the same main options. They still differ in the kit directory (`.pm-spec/` and `.specpm/`), the naming and number of agent commands, and in that Portunix replaces existing command files. Change the specification first, then both.
- A new top-level file or directory adopters need goes to both `KIT_ITEMS` in `_assets.py` and `force-include` in `pyproject.toml`.
- A new command specification in `commands/` gets its agent adapters automatically, from its `## Intent` section.

### Per-project artifact layout

This is the layout adopting projects MUST use for their own artifacts (the kit itself does not host project artifacts):

```text
specs/project/<project-id>/
  project.md       # the Charter (instance of templates/project/charter.md) — REQUIRED
  spec.md          # project specification — optional, a small project uses the Charter
  gantt.md         # AI Plan output (Mermaid)
  risks.md         # AI Plan output
  kpis.md          # AI Plan output
  decisions.md     # ADR-style decision log
  principles/      # records of the principles named in the Charter
  meetings/        # minutes: <YYYYMMDD>-<topic>-minutes.md
  tasks.md         # only when the team has no task tool
  sources/         # source register: sources.json and its generated views
  execution/       # per-milestone sub-acceptance protocols
  validation/      # acceptance test reports
```

Rules:

- The filename `project.md` is **reserved** for the Charter and is the sole file the [PM agent preflight](agents/pm.md) looks for.
- `sources/` lives in the Charter's `artifact_directory` when that is a different directory, next to the documents it registers. It is not a planning artifact: sources MAY be registered before the Charter is active.
- Projects already running in the established way are supported: their Charter is written retroactively and its `adoption_stage` says what leads — see [Gradual adoption](workflows/gradual-adoption.md). Existing plans and boards are not planning artifacts of the kit.
- `<project-id>` is allocated per the adopting org's rule (not prescribed by the kit). Default suggestion: `<ORG>-<YYYY>-<NNN>` or contract-derived.
- No planning artifact (Gantt, risks, KPIs, decisions, status reports) MAY be produced for a project until `project.md` exists, has `status: active`, and names exactly one Project Manager — see the [Initiation gate workflow](workflows/project-initiation.md) and the [Charter template](templates/project/charter.md).
- The previous single-file convention `specs/project/<project-name>.md` is superseded.

### TODO Markers

Use the format `TODO:NNN [INITIALS]: description` with per-file sequential numbering (001, 002, 003, …). Use `TODO:XXX [INITIALS]: …` as a temporary placeholder when the next number is not yet known.

## Per-developer Identity

The PM agent's authoring-party inference (and other Initiation-time conveniences) consults a personal Identity record that lives in your **`CLAUDE.local.md`** at the repository root (gitignored — never committed). Add an `## Identity` block with the following bullets:

```markdown
## Identity

- **Name:** Jane Doe
- **Email:** jane.doe@acme.example
- **Organisation:** Acme Smart Living s.r.o.
- **Position:** Senior Project Manager        # optional
- **Default authoring_party:** supplier       # optional; only used when no contract-side match is possible
```

Required for inference: `Name`, `Email`, `Organisation`. Optional: `Position`, `Default authoring_party`. The file MUST remain gitignored (the kit's root `.gitignore` already excludes it). Absence of the file is legal — the Initiation gate falls back to asking the user. Inference is opportunistic, not load-bearing.

For org-level metadata (legal-name aliases, default sponsor, default authoring party) shared across all developers in your organisation, add a per-org profile at `profiles/<your-org>/identity.yml`. See [`profiles/example-company/identity.yml`](profiles/example-company/identity.yml) for the schema and a worked example.

The full inference algorithm and the role-label → enum mapping live in [`agents/pm.md`](agents/pm.md) → *Authoring-party inference*.

## Per-developer Display Language

Everything **persisted** is always English (see *Language* above). What each developer *sees on screen* — AI assistant chat replies, CLI status messages, interactive prompts — may be set to their preferred language individually:

- Add `**Display Language**: <ISO 639-1 code or English name>` to your **personal** `CLAUDE.local.md` (gitignored — never committed)
- Examples: `**Display Language**: cs` · `**Display Language**: de` · `**Display Language**: English` (default)
- If unset, English is the default
- AI assistants and locale-aware tooling SHOULD honor this; if a tool cannot, English is the safe fallback
- This setting MUST NOT change anything written to a file or sent to a remote system — only what is rendered to the developer's own terminal/chat

## AI Assistant Guidelines

This kit is itself a framework for AI-driven project management. When authoring agent instructions or workflows, dogfood the kit's own conventions.

- Do **not** add "Generated with [Claude Code]" or similar signatures to files
- Do **not** add `Co-Authored-By: Claude` (or any AI co-author trailer) to git commits
- When adding agent prompts, document **Responsibilities**, **Inputs**, and **Outputs** explicitly so the agent can be invoked deterministically
- When adding workflows, write them as numbered, reproducible step sequences with clear entry and exit criteria

## Repository Management

- Main branch is `main`
- License: MIT — see [LICENSE](LICENSE)
- GitHub remote: <https://github.com/CassandraGargoyle/spec-kit-pm>
- Recommended fork model for company customization: keep `CassandraGargoyle/spec-kit-pm` as upstream, fork into your org, rebase regularly (see README → *Upstream & Fork Model*)

## Security Guidelines

- Never run destructive commands (`rm -rf`, `git push --force`, `git reset --hard`, branch deletion) without explicit user confirmation
- Warn about potential data loss before any risky operation
- Treat the user's working tree as authoritative — investigate unfamiliar files before deleting or overwriting
