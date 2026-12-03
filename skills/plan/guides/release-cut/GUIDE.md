---
name: release-cut
description: Ship a versioned release. What goes in and the version, the cut and tag sequence, a staged rollout with its thresholds, and the rollback trigger and its exact command, decided before the first stage.
---

# Releases and rollback

Read `references/release-and-rollback-method.md`.

- Name what goes in, what is held back, and the version before the cut.
- Before the first stage ships, name the rollback trigger, the signals it compares against a baseline taken before the deploy, and the exact rollback command.
- Tagging, publishing, and deploying are the user's to approve.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
