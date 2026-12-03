# Handoff

For passing work to another agent or to a later session. The reader starts with nothing but this text.

## What it contains

- **The task and its mode**: investigate, discuss, or carry on executing. A handoff of work in progress must not turn it back into a proposal.
- **State**: the exact revision (`git rev-parse HEAD`, the branch, whether the tree is dirty), what is done, and what is left.
- **What was verified**, with the command and its result, and what was not.
- **Decisions already accepted.** The reader keeps them unless new evidence breaks them.
- **Authority.** What the user already allowed and where it ends. A handoff carries permission forward; it never adds any. Say plainly that the reader must not push, merge, close, label, or comment in public unless the list says so.
- **Constraints, non-goals, and the condition that means done.**
- **First action**: the one thing to do on arrival.

When the handoff gives one piece of a split task to another agent, write it in this order: the task in one sentence; the exact deliverable; the scope, with the paths it may read and write and what it must not change; the check, a literal command with a pass or fail result; and the state in which the work stops. Anything it needs from another piece is written into the text, since a dependency between pieces orders them but does not pass results.

## Rules

- Point to what already exists (a spec, an issue, a commit, a diff) by URL or name. Do not copy its content.
- Use anchors that work on another machine: repo owner and name, branch, issue or PR URL, a public symbol, a config key, the exact text of an error. Leave out absolute paths, home-directory paths, and the name of your checkout.
- Tell the reader to check the live state first: the repo, the PR, CI. Your snapshot is already old.
- Remove secrets and personal data.
- Save it outside the workspace (the OS temp directory) or give it in the reply, as the user prefers. Do not add it to the repo.

---
Adapted from `handoff` (mattpocock/skills, MIT) and `handoff` (openclaw/agent-skills, MIT). The exact revision, what was verified, and the first action are added. The order for one piece of a split task is adapted from `ulw-work` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
