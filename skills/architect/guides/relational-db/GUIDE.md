---
name: relational-db
description: Relational database work on PostgreSQL or MySQL. The lock a statement takes, an online migration on a large table, choosing and sizing an index, N+1 queries, isolation and retries after a serialization error, when to partition.
---

# Relational databases

Read `references/engine-lock-tables.md`: PostgreSQL locks by statement, MySQL online DDL, the order of an online migration, choosing and sizing an index, N+1 queries, partitioning, and concurrency.

- Ask for the engine, its version, and the table sizes before you propose a statement.
- Give every step of a migration its lock and its rollback.
- Table design is `guides/postgresql-table-design/`. A statement against a production database goes through the `security` skill first.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
