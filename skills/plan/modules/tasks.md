# Split work into tasks

For breaking a plan, a spec, or a conversation into tasks or tickets.

## One PR unless there is a reason

The default is one change in one pull request. Split only for a reason on this list, and name the reason:

- the pieces ship or roll back independently;
- a step must be deployed before the next can start (a schema change before the code that reads it);
- one piece is a mechanical change across the repo that would bury the rest of the diff;
- the whole would not fit one focused review or one fresh session.

## Shape of a task

- Each task cuts a narrow but complete path through every layer it needs: schema, API, UI, tests. It is not one layer of a larger change.
- A finished task can be shown or verified on its own.
- Each task names the tasks that block it. A task with no blockers can start now.
- Prefactoring goes first: make the change easy, then make the easy change.
- A wide refactor (one rename or retype that breaks call sites everywhere) is the exception. Do not force it into a vertical slice; give it its own task with a codemod or script.

For each task write: a short title, what it makes work from the user's point of view, the acceptance criteria as a checklist, the verification command with its expected result, and "blocked by". Leave out file paths and code, which go stale. The exception is a snippet from a prototype that states a decision more exactly than prose can.

Show the list to the user and ask three things: is the size right, are the blocking edges right, should any be merged or split. Change it until they approve. Write files or create tracker issues only when asked, in dependency order, and do not close or edit a parent issue.

## A risk that only shows at scale

When a problem would appear only on the full run (a migration over every tenant, a codemod over every package), do a pilot first: a small, representative part of the real work that includes the hard cases. Fix what it shows before the full run.

## Picking a plan up again

- Record the commit the plan was written against. When you resume, compare it with the current one and reread the files the plan touches. Refresh the steps that drifted.
- Each step has its own check. Run it before the next step.
- Stop and report, instead of improvising, when a step's check fails twice, when the code no longer matches what the plan describes, or when the next step would touch something outside the plan.

---
Adapted from `to-tickets` (mattpocock/skills, MIT). The default of one PR is from `ce-plan` (EveryInc/compound-engineering-plugin, MIT), and resuming a plan from `improve` (shadcn/improve, MIT). The pilot is adapted, with permission, from the `migrate` skill of Factory's Droid CLI. See `../THIRD_PARTY.md`.
