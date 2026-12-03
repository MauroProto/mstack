# Third-party sources

Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.

| Folder | Source | Commit, date | License | Files | What changed |
|---|---|---|---|---|---|
| `reverse-engineer-anything/` | `.agents/skills/reverse-engineer-anything`, [morluto/rea](https://github.com/morluto/rea) | `54a6f08ecb22`, 2026-11-26 | MIT | 9 | `SKILL.md` is renamed `GUIDE.md`. |
| `gdp-ts/` | `skills/gdp-ts`, [rauchg/gdp-ts](https://github.com/rauchg/gdp-ts) | `0b6ebeeec827`, 2026-10-07 | MIT | 6 | `SKILL.md` is renamed `GUIDE.md`. |
| `wrdn-authz/` | `skills/wrdn-authz`, [getsentry/warden-skills](https://github.com/getsentry/warden-skills) | `daf01f970a28`, 2026-08-19 | MIT | 11 | `SKILL.md` is renamed `GUIDE.md`. The two reference files for Sentry's own codebases and the rows that point to them are removed. CVE-2025-55182 is no longer given as an example of a missing authorization check: it is code execution in React Server Components. |
| `wrdn-data-exfil/` | `skills/wrdn-data-exfil`, [getsentry/warden-skills](https://github.com/getsentry/warden-skills) | `daf01f970a28`, 2026-08-19 | MIT | 12 | `SKILL.md` is renamed `GUIDE.md`. The two reference files for Sentry's own codebases and the rows that point to them are removed. The `${CLAUDE_SKILL_ROOT}` prefix is removed from the paths. The Python and TypeScript examples in `references/ssrf.md` carry a comment: they check one DNS answer and connect with another. |
| `wrdn-code-execution/` | `skills/wrdn-code-execution`, [getsentry/warden-skills](https://github.com/getsentry/warden-skills) | `daf01f970a28`, 2026-08-19 | MIT | 11 | `SKILL.md` is renamed `GUIDE.md`. The reference file for Sentry's own codebase and the row that points to it are removed. The `${CLAUDE_SKILL_ROOT}` prefix is removed from the paths. |
| `wrdn-pii/` | `skills/wrdn-pii`, [getsentry/warden-skills](https://github.com/getsentry/warden-skills) | `daf01f970a28`, 2026-08-19 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. The maintainers' spec and eval notes are not copied. |
| `wrdn-dos-review/` | `skills/wrdn-dos-review`, [getsentry/warden-skills](https://github.com/getsentry/warden-skills) | `daf01f970a28`, 2026-08-19 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The maintainers' spec is not copied. |
| `wrdn-gha-workflows/` | `skills/wrdn-gha-workflows`, [getsentry/warden-skills](https://github.com/getsentry/warden-skills) | `daf01f970a28`, 2026-08-19 | MIT | 9 | `SKILL.md` is renamed `GUIDE.md`. The maintainers' spec is not copied. |
| `attack-classes/` | `skills/security-audit`, [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `c1c8a8c14710`, 2026-09-14 | MIT | 12 | `SKILL.md` is renamed `GUIDE.md`. Only the attack-class reference files are copied. The workflow (`SKILL.md`, reconnaissance, hunting, validation, the ledger scripts) is left out, `GUIDE.md` is an index written for mstack, and the `subagent_type` labels are removed. |
| `supabase-postgres-best-practices/` | `skills/supabase-postgres-best-practices`, [supabase/agent-skills](https://github.com/supabase/agent-skills) | `c9be0e931b79`, 2026-10-02 | MIT | 36 | `SKILL.md` is renamed `GUIDE.md`. The row level security example is corrected: it revoked `EXECUTE` from the role that the policy runs as, and described a per-row call as not per-row. |
| `security-best-practices/` | `skills/.curated/security-best-practices`, [openai/skills](https://github.com/openai/skills) | `49f948faa925`, 2026-06-23 | Apache-2.0 | 12 | `SKILL.md` is renamed `GUIDE.md`. The `agents/` metadata file is not copied. |
| `data-share-review/` | `agent-skills/omh-data-share-review`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 4 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. |

## Copyright notices

- morluto/rea: Copyright (c) 2026 morluto. `licenses/MIT-morluto-rea.txt`
- rauchg/gdp-ts: Copyright (c) 2026 Guillermo Rauch. `licenses/MIT-rauchg-gdp-ts.txt`
- getsentry/warden-skills: Copyright (c) 2026 Functional Software, Inc. dba Sentry. `licenses/MIT-getsentry-warden-skills.txt`
- cloudflare/security-audit-skill: Copyright (c) 2025-2026 Cloudflare, Inc. `licenses/MIT-cloudflare-security-audit-skill.txt`
- supabase/agent-skills: Copyright (c) 2026 Supabase. `licenses/MIT-supabase-agent-skills.txt`
- openai/skills: see the license file. `licenses/Apache-2.0-openai-skills.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`
