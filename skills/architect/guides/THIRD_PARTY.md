# Third-party sources

Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.

| Folder | Source | Commit, date | License | Files | What changed |
|---|---|---|---|---|---|
| `supabase/` | `skills/supabase`, [supabase/agent-skills](https://github.com/supabase/agent-skills) | `c9be0e931b79`, 2026-10-02 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The changelog, the feedback form and two general work rules are removed. |
| `postgresql-table-design/` | `plugins/database-design/skills/postgresql-table-design`, [wshobson/agents](https://github.com/wshobson/agents) | `c96b5f6552db`, 2026-11-24 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. `now()` is replaced by `clock_timestamp()` in the list of volatile defaults: `now()` is stable. The column order of a composite index and the way partitions are pruned are corrected against the PostgreSQL documentation. |
| `ai-sdk/` | `skills/ai-sdk`, [vercel/ai](https://github.com/vercel/ai) | `0ebc3a9c35d6`, 2026-11-29 | Apache-2.0 | 1 | `SKILL.md` is renamed `GUIDE.md`. The sections that promote the AI Gateway and DevTools are removed; the model list stays. |
| `error-discovery/` | `skills/error-discovery`, [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | `80d5f7b0127c`, 2026-09-24 | Apache-2.0 | 3 | `SKILL.md` is renamed `GUIDE.md`. |
| `eval-audit/` | `skills/eval-audit`, [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | `80d5f7b0127c`, 2026-09-24 | Apache-2.0 | 2 | `SKILL.md` is renamed `GUIDE.md`. The name of a skill that is not copied is removed. |
| `write-code-eval/` | `skills/write-code-eval`, [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | `80d5f7b0127c`, 2026-09-24 | Apache-2.0 | 2 | `SKILL.md` is renamed `GUIDE.md`. |
| `write-judge-prompt/` | `skills/write-judge-prompt`, [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | `80d5f7b0127c`, 2026-09-24 | Apache-2.0 | 2 | `SKILL.md` is renamed `GUIDE.md`. |
| `validate-evaluator/` | `skills/validate-evaluator`, [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | `80d5f7b0127c`, 2026-09-24 | Apache-2.0 | 2 | `SKILL.md` is renamed `GUIDE.md`. |
| `generate-synthetic-data/` | `skills/generate-synthetic-data`, [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | `80d5f7b0127c`, 2026-09-24 | Apache-2.0 | 2 | `SKILL.md` is renamed `GUIDE.md`. |
| `evaluate-rag/` | `skills/evaluate-rag`, [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | `80d5f7b0127c`, 2026-09-24 | Apache-2.0 | 2 | `SKILL.md` is renamed `GUIDE.md`. The textbook formulas of the metrics are removed, and the example grid keeps its sizes without its invented scores. |
| `backend/` | `agent-skills/omh-backend`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 4 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. `references/schema-migration.md` and `references/contract-tests.md` are not copied: mstack's `change-impact` and `testing` modules cover them, and the one pointer to the first is replaced. Sentences about the oh-my-hermes runtime and names of its other skills are removed or replaced by the guide that does that job here. |
| `relational-db/` | `agent-skills/omh-relational-db`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. Sentences about the oh-my-hermes runtime and names of its other skills are removed or replaced by the guide that does that job here. |
| `data-pipelines/` | `agent-skills/omh-data-pipelines`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. Sentences about the oh-my-hermes runtime and names of its other skills are removed or replaced by the guide that does that job here. |
| `iac-change/` | `agent-skills/omh-iac-change`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. Sentences about the oh-my-hermes runtime and names of its other skills are removed or replaced by the guide that does that job here. |
| `workers-best-practices/` | `skills/workers-best-practices`, [cloudflare/skills](https://github.com/cloudflare/skills) | `ff191de7d903`, 2026-11-24 | Apache-2.0 | 4 | `SKILL.md` is renamed `GUIDE.md`. The section and the file about sending feedback to the maintainers are removed. Skill names are replaced by links. |
| `wrangler/` | `skills/wrangler`, [cloudflare/skills](https://github.com/cloudflare/skills) | `ff191de7d903`, 2026-11-24 | Apache-2.0 | 1 | `SKILL.md` is renamed `GUIDE.md`. The section and the file about sending feedback to the maintainers are removed. The name of a skill that is not copied is removed. |
| `durable-objects/` | `skills/durable-objects`, [cloudflare/skills](https://github.com/cloudflare/skills) | `ff191de7d903`, 2026-11-24 | Apache-2.0 | 3 | `SKILL.md` is renamed `GUIDE.md`. The section and the file about sending feedback to the maintainers are removed. `references/workers.md` is replaced by a link to `../workers-best-practices/`. |

## Copyright notices

- supabase/agent-skills: Copyright (c) 2026 Supabase. `licenses/MIT-supabase-agent-skills.txt`
- wshobson/agents: Copyright (c) 2024 Seth Hobson. `licenses/MIT-wshobson-agents.txt`
- vercel/ai: Copyright 2023 Vercel, Inc. `licenses/Apache-2.0-vercel-ai.txt`
- ai-evals-course/evals-skills: see the license file. `licenses/Apache-2.0-ai-evals-course-evals-skills.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`
- cloudflare/skills: see the license file. `licenses/Apache-2.0-cloudflare-skills.txt`
