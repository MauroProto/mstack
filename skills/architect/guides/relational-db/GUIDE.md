---
name: relational-db
description: Relational database work on PostgreSQL or MySQL. The lock a statement takes, an online migration on a large table, choosing and sizing an index, N+1 queries, isolation and retries after a serialization error, when to partition.
---

# Relational databases

Read `references/engine-lock-tables.md`: PostgreSQL locks by statement, MySQL online DDL, the order of an online migration, choosing and sizing an index, N+1 queries, partitioning, and concurrency.

- Ask for the engine, its version, and the table sizes before you propose a statement.
- Give every step of a migration its lock and its rollback.
- Table design is `guides/postgresql-table-design/`. A statement against a production database goes through the `security` skill first.
