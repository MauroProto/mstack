---
name: attack-classes
description: Attack classes by kind of target, from Cloudflare's security-audit skill. A reference for a security review.
---

# Attack classes

Reference lists of what to look for, by kind of target. Start with `ATTACK-CLASSES.md`, which also says which of the other files applies:

| Target | File |
|---|---|
| Any | `ATTACK-CLASSES.md` |
| HTTP, sessions, OAuth, SAML, JWT, API keys | `WEB-PROTOCOL-AND-AUTH.md` |
| Browser code, extensions, webviews | `CLIENT-SIDE.md` |
| LLM apps, agents, MCP | `AI-AND-LLM.md` |
| Multi-tenant data, export, deletion | `DATA-ISOLATION-AND-LIFECYCLE.md` |
| IAM, containers, serverless, infrastructure as code | `CLOUD-AND-DEPLOYMENT.md` |
| Dependencies, CI, release, updates | `SUPPLY-CHAIN-AND-RELEASE.md` |
| gRPC, queues, webhooks, custom protocols | `PROTOCOLS-RPC-AND-MESSAGING.md` |
| CPU, memory, quota, spend | `RESOURCE-EXHAUSTION-AND-AVAILABILITY.md` |
| Native apps, deep links, local IPC | `DESKTOP-MOBILE-AND-LOCAL-IPC.md` |
| C, C++, unsafe Rust, parsers, kernels | `MEMORY-SAFETY-AND-BINARY.md` |

The files come from a workflow that splits the work among sub-agents and keeps a coverage ledger. That workflow is not included. Where a file says "Phase 1" or "include in every agent prompt", read it as: know the target first, and apply the listed discipline yourself. Use the procedure in `../../modules/discovery.md`.
