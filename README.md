# mstack

[![tests](https://github.com/MauroProto/mstack/actions/workflows/tests.yml/badge.svg)](https://github.com/MauroProto/mstack/actions/workflows/tests.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

mstack gives coding agents nine entry points to 67 modules and 116 guides. It works with Claude Code, Codex, Cursor, Droid, Gemini CLI, Antigravity and opencode.

Routine edits need only a check of the result. For harder tasks, each pack points to the file with the relevant check or tool. A request to improve something automatically uses [sharpen](skills/plan/modules/sharpen.md) and proceeds with the requested work. Questions and audits stay read-only.

**In 0.5.0** the base rules live in one place. Six standalone modules now share their checks with related work. [Change impact](skills/mstack/modules/change-impact.md) covers code structure and cleanup. [Research](skills/mstack/modules/research.md) covers documentation. [Prototypes](skills/plan/modules/prototype.md) cover product choices, [handoffs](skills/plan/modules/handoff.md) include task splitting and [kickoff](skills/plan/modules/kickoff.md) includes new repositories.

## Install

```
curl -fsSL https://raw.githubusercontent.com/MauroProto/mstack/main/install.sh | bash
```

Use the same command to install or update. It detects supported tools and refreshes managed rules. Restart the tool or open a new session.

| Option | What it does |
|---|---|
| `--only claude,codex` | Installs only in the tools named |
| `--dry-run` | Prints what it would run and changes nothing |
| `--check` | Checks local skill files, cache versions and managed instructions without installing or changing anything |
| `--uninstall` | Removes mstack from the tools |
| `--no-rules` | Does not add the base rules to a tool's global instructions file |

Pass an option after `bash -s --`, for example `... | bash -s -- --dry-run`.

<details>
<summary>Install by hand, one tool at a time</summary>

| Tool | Command |
|---|---|
| Claude Code | `claude plugin marketplace add MauroProto/mstack && claude plugin install mstack@mstack` |
| Codex | `codex plugin marketplace add MauroProto/mstack && codex plugin add mstack@mstack` |
| Droid | `droid plugin marketplace add https://github.com/MauroProto/mstack && droid plugin install mstack@mstack` |
| Gemini CLI | `gemini extensions install https://github.com/MauroProto/mstack` |
| Antigravity | `agy plugin install https://github.com/MauroProto/mstack` |
| Cursor | `git clone https://github.com/MauroProto/mstack ~/.mstack`, then link each folder of `~/.mstack/skills/` into `~/.cursor/skills/` |
| opencode | The same clone, linked into `~/.config/opencode/skills/` |

Inside Claude Code: `/plugin marketplace add MauroProto/mstack`, then `/plugin install mstack@mstack`. To try a local clone without installing it: `claude --plugin-dir /path/to/mstack`.

For Cursor and opencode, the script leaves other skill folders and links alone. It reports incomplete folders and broken links as failures. It also preserves instruction files with unmatched or repeated mstack markers and reports the conflict.

Any other agent that reads `SKILL.md` files can use the folders under `skills/` directly.

</details>

## How the base stays loaded

From a checkout, run `bash install.sh --check` to inspect the files for all detected tools. Use `--only cursor,codex` to narrow the check. For versioned caches it inspects the highest version on disk, or the most recent Droid cache. A host update can refresh the plugin cache while leaving an older global rules block. Rerun the installer for that tool if the managed rules are stale. This checks files only. A host may have a different version active or the plugin disabled.

The base rules and pack selection live in [`skills/mstack/RULES.md`](skills/mstack/RULES.md). Each tool loads it in its own way:

| Tool | How |
|---|---|
| Claude Code | A session-start hook of the plugin prints the file |
| Gemini CLI | The extension declares it as its context file |
| Codex, Droid, opencode | The install script writes it into the tool's global `AGENTS.md`, between `<!-- mstack:start -->` and `<!-- mstack:end -->`. The rest of that file is left alone, and `--uninstall` removes the block |
| Antigravity | The plugin ships it as an always-on rule, `rules/mstack.md` |
| Cursor | `rules/mstack.mdc` is an always-on rule for an install as a Cursor plugin. With the install script, which links the skills, it is not loaded: the agent still finds each pack by its description |

## The packs

| Pack | When to use it | Modules + guides |
|---|---|---:|
| [`mstack`](skills/mstack/SKILL.md) | Debugging, regression tests, reviews, migrations, documentation and project verification | 29 |
| [`plan`](skills/plan/SKILL.md) | Open-ended requests, tickets, project setup, prototypes, handoffs and releases | 10 |
| [`architect`](skills/architect/SKILL.md) | Interfaces, shared state, retries, databases, infrastructure and LLM evaluations | 29 |
| [`security`](skills/security/SKILL.md) | Permissions, dependencies, data sharing, incidents and defensive review | 23 |
| [`design`](skills/design/SKILL.md) | UI, accessibility, landing pages, reports, charts, slides and social cards | 52 |
| [`motion`](skills/motion/SKILL.md) | Shot planning, device frames, video editing and rendering | 16 |
| [`ml`](skills/ml/SKILL.md) | Statistics, data quality, training and model evaluation | 17 |
| [`games`](skills/games/SKILL.md) | Simulation, replay, sprite sheets and playability | 3 |
| [`learn`](skills/learn/SKILL.md) | Guided practice, courses and explanations on request | 4 |

## How it is built

Inside a pack there are two kinds of skill. A **module** is written or adapted for mstack. A **guide** is a skill that someone else wrote, copied whole at a named commit.

```
skills/<pack>/
  SKILL.md          the index: which signal opens which file
  TECH.md           optional index for specialized tasks
  modules/          text written or adapted for mstack
  references/       optional supporting material for a module
  THIRD_PARTY.md    where each module comes from
  licenses/
  guides/<name>/    a third-party skill, with SKILL.md renamed GUIDE.md
  guides/THIRD_PARTY.md
  guides/licenses/
```

- **One entry per subject.** A tool registers only the nine pack indexes. Renaming each copied `SKILL.md` to `GUIDE.md` is what keeps a guide from registering on its own.
- **Every source is recorded.** Each row of a `THIRD_PARTY.md` gives the repository, the commit, its date, the license, and what changed.
- **The copies are rebuilt by a script.** `tools/vendor_tech.py` copies each guide from its source and applies the listed edits, so a change is never made by hand.
- **One hook, and it only prints.** The plugin's single hook runs `cat` on the rules file when a session starts. There is no MCP server and nothing runs per message.
- **Nothing publishes or spends by default.** Where a copied skill uploaded a model, created a public page, or started a paid job on its own, the copy does it only when the user asks. The change is listed.
- **What could not be copied is named.** A pack can list external references in its index or link to the reasons in its source notes, as [design does](skills/design/THIRD_PARTY.md#not-copied).

## Licenses

The text and code written for mstack are under the [MIT License](LICENSE).

The copied guides and the adapted modules keep the licenses of their sources: MIT, Apache-2.0, and BSD-3-Clause. The license texts are in the `licenses/` folder of each skill, and each `THIRD_PARTY.md` lists what came from where. Modified copies of Apache-2.0 sources say what changed.

## Development

```
python3 -B -m unittest discover -s tests
```

The tests check the manifests of every tool, the provenance tables, the license files, the links from each index, and the install script. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to propose a skill, and [SECURITY.md](SECURITY.md) to report a problem.
