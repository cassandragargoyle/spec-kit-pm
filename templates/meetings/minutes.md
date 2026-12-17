# Meeting Minutes — Specification & Template

## Convention

Minutes are the record of a meeting and the source of the decisions and tasks that came out of
it. They live in `meetings/<YYYYMMDD>-<topic>-minutes.md` in the project's `artifact_directory`,
where the [source register](../sources/source-register.md) finds them and gives them a code.

## Rules

1. **Decisions, tasks, and open questions are separate.** A wish or an opinion is none of them.
2. **A decision names who made it.** It is copied to the
   [decision log](../decisions/decision-log.md) with the code of the minutes.
3. **A task has one owner and a date.** It is entered on the task board with the code of the
   minutes; the board holds its further life, the minutes are not updated.
4. **A change of scope is a decision**, never only a task.
5. **Minutes are agreed.** They are `draft` until participants had the chance to object, then
   `agreed`. Only agreed minutes are evidence.
6. **Agreed minutes are not edited.** A mistake is corrected in the next minutes.
7. An AI agent MAY draft minutes from a transcript or notes. It MUST mark what it is not sure of
   `<<TO CONFIRM>>` and MUST NOT fill in a missing owner or date.

## Template

```markdown
---
title: <Topic>
project_id: <project-id>
date: <YYYY-MM-DD>
status: draft  # draft | agreed
author: <Full name>
---

# <Topic>

- **Present:** <Name (role)>, <…>
- **Absent:** <Name (role)>

## Summary

<Two or three sentences: what changed for the project.>

## Decisions

| # | Decision | Decided by | Reason |
| --- | -------- | ---------- | ------ |
| 1 | <…> | <Name> | <…> |

## Tasks

| # | Task | Owner | Due | Basis |
| --- | ---- | ----- | --- | ----- |
| 1 | <…> | <Name> | <YYYY-MM-DD> | <D-004 / REQ-003> |

## Open questions

- <Question> — <who answers it, by when>
```
