---
name: data-share-review
description: Before a dataset, log, ticket export, or database dump leaves the team. Classify the fields, keep only what the destination needs, pseudonymize with a mapping that stays local, count what remains, and record what was shared.
---

# Data leaving the team

Read `references/data-share-method.md`, then `toolkit/README.md` before you run `toolkit/scripts/residual_scan.py`. The script uses only the Python standard library and no network.

- Ask where the file goes and what the destination needs it for before you touch a field.
- The script counts pattern hits. Its `redacted` verdict does not count the groups smaller than k that section 4 of the method describes: count those yourself.
- Section 6 describes what the Hermes agent redacts on its own. Nothing here does that for you.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
