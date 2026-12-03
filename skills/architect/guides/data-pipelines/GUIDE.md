---
name: data-pipelines
description: ETL, ELT, or streaming jobs. Reruns that are safe, schema changes with readers you do not know, replay and backfill, data-quality checks, lineage, late data, and what exactly-once means.
---

# Data pipelines

Read `references/pipeline-method.md`.

- Ask what makes a row unique at the sink before you plan a rerun.
- Bound the window and the targets before a replay or a backfill.
- Retries and state that several writers share are in `modules/shared-state.md`.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
