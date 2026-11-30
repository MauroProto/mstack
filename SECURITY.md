# Security

## Reporting a problem

Report it in private with [GitHub's advisory form](https://github.com/MauroProto/mstack/security/advisories/new). Please do not open a public issue for it.

Useful reports for this project:

- a skill, a module, or a guide that makes an agent run a command, send data, or publish something that the user did not ask for;
- a script in the repository that is unsafe to run;
- text in a copied guide that works as an instruction to the agent against the user;
- a problem in `install.sh`.

Say which file and which line, and what the agent or the script does.

## What the plugin runs

mstack is text and a few scripts. It has no MCP server. Its one hook, in `hooks/hooks.json`, runs `cat` on `skills/mstack/RULES.md` when a Claude Code session starts, so the base rules are in context. Nothing runs per message. Any other script runs only when the agent follows a guide that calls for it.

`install.sh` runs each tool's own plugin command. For Cursor and opencode it clones this repository to `~/.mstack` and creates links. For Codex, Droid, and opencode it also writes the base rules into the tool's global `AGENTS.md`, inside a marked block; `--no-rules` skips that. `--dry-run` prints every command first.

## Third-party text

The guides under `guides/` were written by other people and were read before being copied. They are pinned to the commit named in each `THIRD_PARTY.md`, so a later change upstream does not reach an install until the copy is rebuilt and reviewed.
