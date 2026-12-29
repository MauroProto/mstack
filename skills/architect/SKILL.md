---
name: architect
description: Module and API design, cross-package changes, retries, concurrency, shared data, LLM calls and evals, database migrations and cloud infrastructure. Skip local style cleanup.
---

# architect

- Interfaces → `modules/module-design.md`. Imports across packages → `modules/package-boundaries.md`.
- Domain terms → `modules/domain-model.md`. State transitions → `modules/state-models.md`.
- Retries, interrupted writes or concurrency → `modules/shared-state.md`.
- Provider calls → `modules/llm-calls.md`.
- Recurring agent error → `modules/repeated-mistakes.md`. Requested retrospective → `modules/retro.md`.
- Endpoints, webhooks, queues and pooling → `guides/backend/GUIDE.md`.
- Indexes, locks, queries and migrations → `guides/relational-db/GUIDE.md`.
- Infrastructure as code → `guides/iac-change/GUIDE.md`. Apply only on request.

For Supabase, Cloudflare, AI SDK or LLM evaluations, follow `TECH.md`. Do not install tools, delegate or modify infrastructure without authorization.
