# mstack

A plugin of skills for coding agents. Work in progress.

| Skill | What it covers |
|---|---|
| `mstack` | The base: eight rules for coding work and modules for debugging, tests, code shape, change impact, measuring, closing and review, cleanup, research, and prose |
| `plan` | Interviewing a plan, sharpening a request, prototypes, splitting work into tasks, handoffs, and pull requests |
| `architect` | Module design, package boundaries, the domain model, simplification, retries and shared state |
| `security` | A review in four steps (security model, discovery, verification, fix), dependency alerts, auditing a skill or MCP server, incidents, and reference guides by class of bug |
| `design` | Typography, color, layout, motion, accessibility, interface copy, gestures, mobile web, building from a design, and reviewing an interface |
| `motion` | Device frames, product photos and films of software rendered to MP4, ffmpeg cuts, and shot direction |
| `learn` | A guided tutoring session, a course over several sessions, and tracing a value through a codebase |
| `ml` | Experiment rigor (splits without leaks, baselines, seeds), statistics, Bayesian models, forecasting backtests, fine-tuning language and embedding models, GPU memory, and evaluation logs |
| `mesa` | Asks several AI models the same question and compares their votes (in Spanish for now) |

Each pack also holds guides for one technology, under `guides/`. They are skills written by other people, copied at a named commit. `guides/THIRD_PARTY.md` in each pack lists the source, the commit, the license, and what changed. The license texts are in `guides/licenses/` and `licenses/`.

## Install

The same `skills/` folder is read by every tool. Each tool has its own manifest at the root.

| Tool | Command | Manifest |
|---|---|---|
| Claude Code | `/plugin install mstack --marketplace MauroProto/mstack` | `.claude-plugin/` |
| Codex | `codex plugin marketplace add MauroProto/mstack`, then `codex plugin add mstack@mstack` | `.codex-plugin/`, `.agents/plugins/marketplace.json` |
| Cursor | Add the repository as a plugin in Cursor's settings | `.cursor-plugin/` |
| Antigravity | Clone the repository, then `agy plugin install <path>` | `.antigravity-plugin/` |
| Droid | `droid plugin marketplace add https://github.com/MauroProto/mstack`, then `droid plugin install mstack@mstack` | `.factory-plugin/` |
| Gemini CLI | `gemini extensions install https://github.com/MauroProto/mstack` | `gemini-extension.json` |

To try it from a local clone in Claude Code: `claude --plugin-dir /path/to/mstack`.

What was checked: `claude plugin validate`, `agy plugin validate`, and `gemini extensions validate` pass, and Codex installs the plugin from a local marketplace. The Cursor and Droid manifests follow the format of other published plugins and have not been installed yet.

Any other agent that reads `SKILL.md` files can use the folders under `skills/` directly.

## Tests

```
python3 -B -m unittest discover -s tests
```

`docs/catalogo.md` and `web/` are the working notes of the selection, in Spanish.
