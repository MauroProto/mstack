# Retrospective of a session

On request. Review one session and propose changes to the agent's environment so that the next run goes better. You propose; the user decides what gets applied.

Read the primary source: the transcript or logs of the session the user names, or the current one. Look for candidates in eight categories, each with the moment in the session that shows it.

| Category | Look for | Evidence |
|---|---|---|
| Navigation | Files that were hard to find, hidden dependencies between files | A long search for one piece of information |
| Automated checks | An error a linter, a type, or a test could have caught | The agent made the error and a human or a later step caught it |
| Standards | A rule to add, clarify, or remove | A review comment that repeats |
| Global instructions | Lines in `AGENTS.md` or `CLAUDE.md` that belong in a check or a narrower doc | The file is large |
| Tool cost | An expensive call that could be cheaper, a tool with wasteful output | A call that returned far more than was used |
| Instructions that change nothing | Lines the agent would follow anyway, or never follows | Behavior is the same with and without them |
| Access to information | Logs, a read-only view of a service, a doc the agent could not reach | A decision made without a fact that existed |
| A stuck run | A loop, a drift from the goal, a turn that ends silently | The same call repeated unchanged after an error; the goal changing right after a compaction of the context; a turn that ends with no message after a tool result; a background process nobody waited for |

Two rules:

- Before you propose a new check, read the repo's own check command and its CI. A check that exists but is not wired in gets connected. Do not write a second one.
- A mechanical mistake (a fixed pattern, a banned API, an import shape, a file in the wrong place) gets a deterministic check. A rule in prose is for judgment calls.

Present the candidates in order of what they cost during the session. For each: the evidence, the change, and where it would live.

---
Adapted from `retro` (mattpocock/skills, MIT). The call to another skill and the split between an implementing agent and a reviewing agent are removed. The row on a stuck run is adapted from `omh-agent-debug` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
