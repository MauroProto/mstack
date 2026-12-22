---
name: git-workflow
description: Repair git state. A merge or rebase conflict, a bisect for the commit that broke something, a history rewrite, a stack of branches to restack, a lost commit, a committed secret, shared checkouts and worktrees.
---

# Repairing git state

Read `references/git-repair-method.md`. Its sections go in the order you need them: what is pushed, the recovery point, conflicts, bisect, history rewrite, stacked branches, cherry-pick and lost commits, shared checkouts and worktrees.

- Before you change anything, name what is already pushed: each branch, its local and remote head, and whether others may have fetched it.
- Before any step that rewrites history, name its recovery point.
- A force push, a rewrite of a branch others use, or a reset that drops work needs the user's go-ahead.
- A committed secret is rotated first. The `security` skill covers the leak.
