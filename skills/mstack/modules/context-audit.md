# Context audit

For a request to audit what the agent loads in every session. The result is a report. Edit none of the audited files, including the findings with no risk.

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

1. **Cost.** The tokens it spends for the behavior it buys.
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

---
Adapted from `context-audit` (garrytan/gbrain, MIT). See `../THIRD_PARTY.md`.
