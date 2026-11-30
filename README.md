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

One command installs it in every supported tool found on the machine:

```
curl -fsSL https://raw.githubusercontent.com/MauroProto/mstack/main/install.sh | bash
```

It is safe to run again: it updates what is already there. Then restart the tool or open a new session.

- Only some tools: `curl -fsSL https://raw.githubusercontent.com/MauroProto/mstack/main/install.sh | bash -s -- --only claude,codex`
- See what it would do: add `--dry-run`.
- Remove it: add `--uninstall`.

What the script runs for each tool, if you prefer to do it by hand:

| Tool | Command |
|---|---|
| Claude Code | `claude plugin marketplace add MauroProto/mstack && claude plugin install mstack@mstack` |
| Codex | `codex plugin marketplace add MauroProto/mstack && codex plugin add mstack@mstack` |
| Droid | `droid plugin marketplace add https://github.com/MauroProto/mstack && droid plugin install mstack@mstack` |
| Gemini CLI | `gemini extensions install https://github.com/MauroProto/mstack` |
| Antigravity | `agy plugin install https://github.com/MauroProto/mstack` |
| Cursor | Clones the repository to `~/.mstack` and links each skill into `~/.cursor/skills/` |
| opencode | Clones the repository to `~/.mstack` and links each skill into `~/.config/opencode/skills/` |

Inside Claude Code the same install is `/plugin marketplace add MauroProto/mstack`, then `/plugin install mstack@mstack`. To try a local clone without installing: `claude --plugin-dir /path/to/mstack`.

For Cursor and opencode the script never replaces a skill folder that is already there: it leaves it and says so.

What was checked: the script was run twice, then with `--uninstall`, against a temporary home folder, and each tool listed the plugin afterwards: Claude Code, Codex, Droid, Gemini CLI, and Antigravity, plus the links for Cursor and opencode. Loading the skills inside the Cursor app was not checked.

Any other agent that reads `SKILL.md` files can use the folders under `skills/` directly.

## Tests

```
python3 -B -m unittest discover -s tests
```

`docs/catalogo.md` and `web/` are the working notes of the selection, in Spanish.
