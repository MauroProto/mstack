# mstack

[![tests](https://github.com/MauroProto/mstack/actions/workflows/tests.yml/badge.svg)](https://github.com/MauroProto/mstack/actions/workflows/tests.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Nine packs of skills for coding agents, in one plugin: 189 skills in all. It works in Claude Code, Codex, Cursor, Droid, Gemini CLI, Antigravity, and opencode.

The agent starts with eight base rules and opens packs as needed. Each pack has an index that points to the files for the task. A login change opens `security`. A new component opens `design`, which follows the project's visual identity and checks accessibility.

For an open-ended improvement, the agent automatically uses [sharpen](skills/plan/modules/sharpen.md) from `plan`. It turns your request into a concrete goal and a check, then carries out the changes you asked for. Questions and audits stay read-only.

Routine changes finish with a quick check of the diff and the actual result. A requested code review, a risky change or an unclear impact calls for a [full review](skills/mstack/modules/closing.md), even for a one-line edit.

For a ticket, [kickoff](skills/plan/modules/kickoff.md) follows the requested scope. Ask for a diagnosis to get findings or ask for a fix to get implementation and verification. [Debugging](skills/mstack/modules/debugging.md) starts with a focused reproduction and expands for complex or recurring failures. [Swift](skills/mstack/modules/swift.md) and [TypeScript](skills/mstack/modules/typescript.md) open examples by topic.

## Install

```
curl -fsSL https://raw.githubusercontent.com/MauroProto/mstack/main/install.sh | bash
```

The script finds the supported tools on the machine and installs mstack in each one. Restart the tool, or open a new session, to load the skills.

| Option | What it does |
|---|---|
| `--only claude,codex` | Installs only in the tools named |
| `--dry-run` | Prints what it would run and changes nothing |
| `--check` | Checks local skill files, cache versions and managed instructions without installing or changing anything |
| `--uninstall` | Removes mstack from the tools |
| `--no-rules` | Does not add the base rules to a tool's global instructions file |

Pass an option after `bash -s --`, for example `... | bash -s -- --dry-run`. The script can be run again: it updates what is already installed.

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

From a checkout, run `bash install.sh --check` to inspect the files for all detected tools. Use `--only cursor,codex` to narrow the check. For versioned caches it inspects the highest version on disk, or the most recent Droid cache. This checks files only. A host may have a different version active or the plugin disabled.

The base rules and the table that says which pack to open are one short file, [`skills/mstack/RULES.md`](skills/mstack/RULES.md). Each tool loads it in its own way:

| Tool | How |
|---|---|
| Claude Code | A session-start hook of the plugin prints the file |
| Gemini CLI | The extension declares it as its context file |
| Codex, Droid, opencode | The install script writes it into the tool's global `AGENTS.md`, between `<!-- mstack:start -->` and `<!-- mstack:end -->`. The rest of that file is left alone, and `--uninstall` removes the block |
| Antigravity | The plugin ships it as an always-on rule, `rules/mstack.md` |
| Cursor | `rules/mstack.mdc` is an always-on rule for an install as a Cursor plugin. With the install script, which links the skills, it is not loaded: the agent still finds each pack by its description |

Checked in Claude Code with six requests that name no skill. A file download behind a login opened `security`, a pricing section opened `design`, a comparison of two classifiers opened `ml`, "add multi-tenant support" opened `plan`, and two workers overwriting one row opened `architect`. Renaming a variable opened nothing.

## The packs

| Pack | Use it for | Skills inside |
|---|---|---|
| [`mstack`](skills/mstack/SKILL.md) | The base. Eight rules for coding work, and modules for debugging, production outages, tests, code shape, change impact, measuring, closing and review, a second review with fresh context, work of many steps, a verification skill for your project, cleanup, research, and prose; guides for repairing git state, native debugging, and Rust | 32 |
| [`plan`](skills/plan/SKILL.md) | Interviewing a plan, sharpening a request, prototypes, product and scope choices, splitting work into tasks, handoffs, setting up a new repository, pull requests, releases and rollback, and store releases of mobile apps | 13 |
| [`architect`](skills/architect/SKILL.md) | Module design, package boundaries, the domain model, state models, simplification, retries, shared state, and calls to an LLM provider; backend contracts, database locks and migrations, data pipelines, and infrastructure-as-code changes | 29 |
| [`security`](skills/security/SKILL.md) | A review in four steps (security model, discovery, verification, fix), dependency alerts, auditing a skill or an MCP server, incidents, data that leaves the team, and references by class of bug and by framework | 23 |
| [`design`](skills/design/SKILL.md) | Typography, color, layout, motion, accessibility, interface copy, forms and dialogs, component state, gestures, mobile web and phone layouts, terminal interfaces, building from a design, and reviewing an interface; landing pages, reports, slide decks, social cards, and charts of data | 52 |
| [`motion`](skills/motion/SKILL.md) | Device frames, product photos and films of software rendered to MP4, ffmpeg cuts, shot direction, breaking down a reference video, and a full production method for videos made from a brief | 16 |
| [`ml`](skills/ml/SKILL.md) | Experiment rigor (splits without leaks, baselines, seeds), analyzing a table, statistics, Bayesian models, forecasting backtests, deciding whether to fine-tune and fine-tuning language and embedding models, GPU memory, evaluation logs, and compressing and serving models | 17 |
| [`games`](skills/games/SKILL.md) | Game AI research: turning a game into a fast simulator, a replay viewer built from its own assets, and training an agent to play it under a budget; sprite sheets cut into aligned frames; checking that a browser game is playable | 3 |
| [`learn`](skills/learn/SKILL.md) | A guided tutoring session, a course over several sessions, tracing a value through a codebase, and explaining a paper section by section | 4 |

## How it is built

Inside a pack there are two kinds of skill. A **module** is written or adapted for mstack. A **guide** is a skill that someone else wrote, copied whole at a named commit.

```
skills/<pack>/
  SKILL.md          the index: which signal opens which file
  modules/          text written or adapted for mstack
  references/       optional supporting material for a module
  THIRD_PARTY.md    where each module comes from
  licenses/
  guides/<name>/    a third-party skill, with SKILL.md renamed GUIDE.md
  guides/THIRD_PARTY.md
  guides/licenses/
```

- **One entry per subject.** A tool registers nine entries, not a hundred and fifty. Renaming each copied `SKILL.md` to `GUIDE.md` is what keeps a guide from registering on its own.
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
