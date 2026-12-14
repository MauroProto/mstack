# Audit instructions

Inspect the host's actual startup rules, imports, global and project instructions and skill metadata. Compare the loaded versions with the source. A cached plugin and its copied rules can differ. Count on-demand references separately. Use a named tokenizer or clearly label estimates.

Read the active instructions. Prioritize conflicts, stale commands, duplication and triggers that catch unrelated tasks. For each finding give the source, behavior at risk, evidence, expected savings and tradeoff. Check the generator before proposing changes. Audits stay read-only.

When asked to edit, keep only hard-to-discover project constraints, verified commands, meaningful pitfalls and permissions. Put specialist details behind a narrow trigger. Preserve other instructions byte for byte, including text around managed markers. Never include secrets.

Validate with actual tasks, including one that should open no guide. Confirm both the result and which files were read.

---
Adapted from context-audit (garrytan/gbrain), omh-agent-instructions and omh-context-budget-review (rlaope/oh-my-hermes), MIT. Shortened for mstack 0.5.0. See `../THIRD_PARTY.md`.
