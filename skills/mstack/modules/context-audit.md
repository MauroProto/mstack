# Audit instructions

An audit ends in a report and edits nothing.

**What loads every session.** List it from this host, do not assume: project and global instruction files with their imports, rules folders, the memory index, hook output, and the name and description of every installed skill. The body of a skill is on demand: count it apart. A cached plugin can differ from its source. Use the host's token count, or label the number as an estimate and give its basis.

**Read each file in full** and look for:

1. Contradictions between files. Report these first.
2. The same rule in two places.
3. Content for one workflow, which belongs in a file read on demand.
4. Stale facts. Check that the file, command or flag is gone before you call it stale.
5. Triggers broad enough to catch unrelated tasks.
6. Values that change every session, such as a date, a count or git state. They change the start of the prompt, so the provider's cache misses from that point on.

For each finding: the quoted text, its file, the tokens it saves, the fix, and the risk. None for an exact duplicate, low for a shorter wording, medium when an edge case could behave differently. If a file is generated, fix its source.

## Writing an instruction file

- Codex and most agents read `AGENTS.md`, and a nested one applies to its folder. Claude Code reads `CLAUDE.md`, Gemini CLI `GEMINI.md`, Cursor `.cursor/rules/*.mdc`, Copilot `.github/copilot-instructions.md`. Keep the text in one and point the others at it, after checking that each tool follows the pointer.
- Put in: build and test commands you ran, generated files with the command that regenerates them, pitfalls with symptom and cause, and conventions the code cannot show.
- Leave out: what the code already says, advice an agent follows anyway, counts and line numbers that the next merge changes, secrets and private hosts.
- In a file partly written by hand, write between two markers and leave the rest byte for byte.

Validate with real tasks, including one that should open no guide.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
