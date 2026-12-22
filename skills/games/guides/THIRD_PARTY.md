# Third-party sources

Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.

| Folder | Source | Commit, date | License | Files | What changed |
|---|---|---|---|---|---|
| `game-autoresearch/` | `.agents/skills/game-autoresearch`, [gameautoresearch/gameautoresearch.github.io](https://github.com/gameautoresearch/gameautoresearch.github.io) | `708509eb569a`, 2026-12-03 | MIT | 11 | `SKILL.md` is renamed `GUIDE.md`. The `agents/` metadata file is not copied, and script paths are relative. Replay verification runs in one session unless delegation is requested. The generated instructions preserve unrelated edits. Budget writes are serialized and retries use a unique job ID. |
| `sprite-forge/` | `agent-skills/omh-sprite-forge`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 8 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. `references/full-contract.md`, the routing contract of that runtime, is not copied. Sentences about the oh-my-hermes runtime and names of its other skills are removed or replaced by the guide that does that job here. `references/procedure.md`, a bilingual form that repeats the other files, is not copied. |

## Copyright notices

- gameautoresearch/gameautoresearch.github.io: Copyright (c) 2026 Game Autoresearch Bench contributors. `licenses/MIT-gameautoresearch-gameautoresearch.github.io.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`
