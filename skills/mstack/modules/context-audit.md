# Context audit

For a request to audit what the agent loads in every session, and for writing an instruction file such as `AGENTS.md` (section 5). An audit ends in a report: edit none of the audited files, including the findings with no risk.

## 1. List what loads every session

List what this tool loads on every turn. Do not assume a fixed list. The usual files:

- the project's `AGENTS.md` or `CLAUDE.md`, and any file they import;
- the user's global instruction file and rules directory;
- the memory index;
- the name and description of every installed skill.

The body of a skill and any file read on demand are out of scope as subjects. They are where content should move to.

Measure each file. When the tool reports an exact token count for its context, use that count. Otherwise estimate from bytes:

```sh
wc -c FILE   # tokens ≈ bytes / 2.8 for Claude models on Markdown
```

State in the report which basis you used. Never present an estimate as a count.

## 2. Read every file in full

Judge each rule or block on six dimensions:

1. **Cost.** The tokens it spends for the behavior it buys. A value that changes every session, such as a date, a count, or git state, costs more: it changes the start of the prompt, so the provider's prompt cache misses from that point on.
2. **Redundancy.** The same rule or fact stated in more than one file.
3. **Contradiction.** Rules, numbers, or policies that conflict across files.
4. **On-demand content.** Content that matters for one workflow only, and belongs in a skill or a file read on demand.
5. **Staleness.** Outdated facts, references to things that no longer exist, memory entries that no longer earn their place. Check that a named file, command, or flag still exists before you call it stale.
6. **Clarity.** An instruction that can be shorter with no change in behavior, or that is ambiguous enough to misfire.

## 3. Give every finding a risk class

- **None.** Deleting an exact duplicate or dead content.
- **Low.** Shortening a rule, or moving content to a skill with a clear trigger.
- **Medium.** A change that could shift behavior in an edge case.

All three classes are recommendations. The class tells the user how closely to review the change.

## 4. Report

```
Context audit, YYYY-MM-DD
Basis: bytes / 2.8, or the tool's exact count
Loaded every session: N files, about N tokens

Contradictions (fix these first)
- file A says "...", file B says "..."

| # | Saves (tokens) | Risk | File | Finding | Evidence (quoted) | Fix, and where it goes |

Candidates to move on demand
- block, source file, proposed trigger
```

Order the table by tokens saved. Every finding quotes its evidence and names its file. When a file is generated from another source, point the fix at the source.

## 5. Writing an instruction file

When the user asks you to write or update `AGENTS.md`, `CLAUDE.md`, or a rules file:

- **Which file.** `AGENTS.md` is read by Codex and most agents, and a nested one applies to its folder. `CLAUDE.md` is read by Claude Code and can point at `AGENTS.md`. `GEMINI.md` is read by Gemini CLI, `.cursor/rules/*.mdc` by Cursor, `.github/copilot-instructions.md` by Copilot. Keep the text in one file and point the others at it, after checking that each tool follows the pointer.
- **A marked region.** In a file that is partly written by hand, write between two markers, such as `<!-- name:start -->` and `<!-- name:end -->`, and leave the rest byte for byte.
- **Sections, in order.** The build and test commands, each marked verified with its date, or unverified. The generated files, with their source, the command that regenerates them, and the check. The checks that compare bytes exactly. The pitfalls, each with its symptom, its cause, and what it cost. The conventions the code cannot show.
- **What never goes in.** A count or a line number that the next merge changes: write the command that counts. A restatement of what the code says. Routine advice an agent follows anyway. A secret or a private hostname: write the name of the variable. A value that changes between sessions, for the cache reason in section 2.


---
Adapted from `context-audit` (garrytan/gbrain, MIT). Section 5 is adapted from `omh-agent-instructions`, and the note on the prompt cache from `omh-context-budget-review` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
