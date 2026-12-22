---
name: data-share-review
description: Before a dataset, log, ticket export, or database dump leaves the team. Classify the fields, keep only what the destination needs, pseudonymize with a mapping that stays local, count what remains, and record what was shared.
---

# Data leaving the team

Read `references/data-share-method.md`, then `toolkit/README.md` before you run `toolkit/scripts/residual_scan.py`. The script uses only the Python standard library and no network.

- Ask where the file goes and what the destination needs it for before you touch a field.
- The script counts pattern hits. Its `redacted` verdict does not count the groups smaller than k that section 4 of the method describes: count those yourself.
