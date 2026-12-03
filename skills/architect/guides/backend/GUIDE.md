---
name: backend
description: Design a server or API change. The auth boundary of each route, error paths, response shape, pagination and cursors, idempotency, transactions under concurrency, timeouts and caches, receiving webhooks, consuming queues, connection pools, and the impact on the clients that already use it.
---

# Backend contracts

| When | Read |
|---|---|
| A new or changed endpoint, handler, or service contract | `references/service-contract.md` |
| Receiving a webhook, consuming a queue, sizing a connection pool | `references/inbound-and-async.md` |
| A change to something that clients, jobs, or other services already read | `references/consumer-impact.md` |

- Fill `service-contract.md` in its order: the auth boundary, then the error paths, then the response shape, and storage last.
- A schema migration follows the expand, migrate, contract steps in the `change-impact` module of `mstack`. Locks and indexes are in `guides/relational-db/`.
- Test the contract through the public interface, as the `testing` module of `mstack` says.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
