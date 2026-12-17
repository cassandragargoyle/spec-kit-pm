# Pre-mortem Record — Template

Copy the block below to `pre-mortem-<YYYYMMDD>.md` in the project's `artifact_directory`
and fill it in during the session. The steps are in [instructions.md](../instructions.md).

````markdown
# Pre-mortem <YYYY-MM-DD> — <project_id>

Project: [<title>](project.md) (`<project_id>`)
Reviewed plan: <link or version of gantt.md / spec.md>
Facilitator: <name>
Participants: <names>

## Scenario

Reviewed: <the whole project / the stage after gate <gate id>>

On <end date of the project or stage> it failed because <goal not reached>.

## Reasons

| # | Reason | Theme | Likelihood | Impact | Chosen |
| --- | --- | --- | --- | --- | --- |
| 1 | <one short sentence> | <data / people / scope / ...> | <scale of risks.md> | <scale of risks.md> | <yes / no> |

## Chosen Reasons

| # | Risk in risks.md | Response | Owner | Warning sign |
| --- | --- | --- | --- | --- |
| 1 | <risk id> | <avoid / reduce / transfer / accept: action> | <name> | <what we will see early> |

## Follow-up

- Next check of the warning signs: <date or event>
- Decisions recorded: <D-NNN, or none>
````
