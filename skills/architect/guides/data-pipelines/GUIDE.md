---
name: data-pipelines
description: ETL, ELT, or streaming jobs. Reruns that are safe, schema changes with readers you do not know, replay and backfill, data-quality checks, lineage, late data, and what exactly-once means.
---

# Data pipelines

Read `references/pipeline-method.md`.

- Ask what makes a row unique at the sink before you plan a rerun.
- Bound the window and the targets before a replay or a backfill.
- Retries and state that several writers share are in `modules/shared-state.md`.
