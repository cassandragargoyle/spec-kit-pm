# Commands

Agent-agnostic specifications of the `/specpm.*` slash commands. This
directory is the single source of truth for what each command does; agent
bundles are thin **adapters** generated from (or hand-authored against)
these specifications.

## Adoption Model

The model follows [github/spec-kit](https://github.com/github/spec-kit):
the kit stores agent-neutral command specifications, and an installer
generates the per-agent command bundle for the agent the adopter chooses.

- **Installer (planned):** `portunix specpm init <project> --ai <agent>` —
  the spec-kit-pm counterpart of spec-kit's
  `specify init <project> --integration <agent>`. It will detect installed
  agents, default sensibly, and unpack the chosen agent's adapter bundle
  into the adopting repository.
- **Until the installer exists:** adapters are hand-authored in the
  adopting repository and MUST link back to the command specification they
  adapt. Hand-authored adapters are replaced by generated ones once
  `portunix specpm init` ships.

## Adapter Layout per Agent

| Agent | Bundle location in the adopting repo | Naming |
| -------------- | ------------------------------------------ | ------------------------- |
| Claude Code | `.claude/skills/specpm-<cmd>/SKILL.md` (skills mode) or `.claude/commands/specpm.<cmd>.md` | `/specpm-<cmd>` / `/specpm.<cmd>` |
| GitHub Copilot | `.github/prompts/specpm.<cmd>.prompt.md` | `/specpm.<cmd>` |
| Gemini CLI | `.gemini/commands/specpm/<cmd>.toml` | `/specpm:<cmd>` |

Skills mode is preferred where the agent supports it (mirrors spec-kit's
`--integration-options="--skills"`).

## Adapter Rules

1. The procedure, gate rules, and outputs come from the specification —
   adapters MUST NOT alter them.
2. Org-specific extensions (extra questions, registries, directory
   conventions) live in the adopting org's profile (`profiles/<org>/`) or
   in the adapter itself, never in the specification.
3. The adapter's conversation language follows the developer's
   `Display Language`; persisted output stays English per kit conventions.
4. On conflict between adapter and specification, the specification wins
   and the adapter MUST surface the difference to the user.

## Available Commands

| Specification | Command | Purpose |
| ------------------- | --------------- | ---------------------------------------- |
| [`init.md`](init.md) | `/specpm.init` | Initiate a managed project (Charter draft, artifact directory) |

Planned (per [README roadmap](../README.md)): `/specpm.spec`,
`/specpm.plan`, `/specpm.risks`, `/specpm.decisions`, `/specpm.review`,
`/specpm.report`.
