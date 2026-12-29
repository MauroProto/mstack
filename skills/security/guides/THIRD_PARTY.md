# Third-party sources

Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.

| Folder | Source | Commit, date | License | Files | What changed |
|---|---|---|---|---|---|
| `wrdn-code-execution/` | `skills/wrdn-code-execution`, [getsentry/warden-skills](https://github.com/getsentry/warden-skills) | `daf01f970a28`, 2026-08-19 | MIT | 11 | `SKILL.md` is renamed `GUIDE.md`. The reference file for Sentry's own codebase and the row that points to it are removed. The `${CLAUDE_SKILL_ROOT}` prefix is removed from the paths. The opening role play is removed. References to files of Sentry's own code are removed, and so are two to files that are not in this guide. |
| `wrdn-gha-workflows/` | `skills/wrdn-gha-workflows`, [getsentry/warden-skills](https://github.com/getsentry/warden-skills) | `daf01f970a28`, 2026-08-19 | MIT | 8 | `SKILL.md` is renamed `GUIDE.md`. The maintainers' spec is not copied. The opening role play is removed. `SOURCES.md` and the configuration of the Warden tool are not copied; its worked cases stay. |
| `security-best-practices/` | `skills/.curated/security-best-practices`, [openai/skills](https://github.com/openai/skills) | `49f948faa925`, 2026-06-23 | Apache-2.0 | 12 | `SKILL.md` is renamed `GUIDE.md`. The `agents/` metadata file is not copied. `GUIDE.md` is rewritten as an index of the ten references, with the notes on TLS, cookies and HSTS. The original describes a general review workflow. |
| `data-share-review/` | `agent-skills/omh-data-share-review`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 4 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. Sentences about the oh-my-hermes runtime and names of its other skills are removed or replaced by the guide that does that job here. The section on what the Hermes agent redacts by itself is removed. |

## Copyright notices

- getsentry/warden-skills: Copyright (c) 2026 Functional Software, Inc. dba Sentry. `licenses/MIT-getsentry-warden-skills.txt`
- openai/skills: see the license file. `licenses/Apache-2.0-openai-skills.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`
