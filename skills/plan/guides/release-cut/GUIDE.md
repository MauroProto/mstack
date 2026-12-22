---
name: release-cut
description: Ship a versioned release. What goes in and the version, the cut and tag sequence, a staged rollout with its thresholds, and the rollback trigger and its exact command, decided before the first stage.
---

# Releases and rollback

Read `references/release-and-rollback-method.md`.

- Name what goes in, what is held back, and the version before the cut.
- Before the first stage ships, name the rollback trigger, the signals it compares against a baseline taken before the deploy, and the exact rollback command.
- Tagging, publishing, and deploying are the user's to approve.
