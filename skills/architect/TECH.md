# architect references

Paths are relative to this pack. Open the matching file only. Check versions against the project.

- Supabase → `guides/supabase/GUIDE.md`. Postgres schemas → `guides/postgresql-table-design/GUIDE.md`.
- Vercel AI SDK → `guides/ai-sdk/GUIDE.md`. Requested Vercel cost audit → `guides/vercel-optimize/GUIDE.md`. Check plan access first. Stay in one session unless delegation was requested.
- Cloudflare Workers → `guides/workers-best-practices/GUIDE.md`. Durable Objects → `guides/durable-objects/GUIDE.md`. Prefer Workers guidance for conflicting platform claims. CLI → `guides/wrangler/GUIDE.md`. Deployment needs authorization.

## LLM evaluation

- Starting point → `guides/evals-start/GUIDE.md`. Map skill names to the guides below.
- Inspect existing traces → `guides/error-discovery/GUIDE.md`. Review serially unless asked to delegate.
- Audit a pipeline → `guides/eval-audit/GUIDE.md`.
- Objective rule → `guides/write-code-eval/GUIDE.md`. Subjective judgment → `guides/write-judge-prompt/GUIDE.md`.
- Calibrate against human labels → `guides/validate-evaluator/GUIDE.md`.
- No traces → `guides/generate-synthetic-data/GUIDE.md`. Annotation UI → `guides/build-review-interface/GUIDE.md`.
- Retrieval quality → `guides/evaluate-rag/GUIDE.md`.
