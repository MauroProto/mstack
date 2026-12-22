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
