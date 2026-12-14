# Bulk changes

Inventory targets, exceptions, consumers and protected local edits. Define success and what should stay unchanged. For repeated edits, look for an existing formatter or migration tool first.

1. Pilot one representative end-to-end slice including an exception. Check the actual artifact before scaling.
2. Prefer a repeatable transformation with a preview, an explicit scope and a second run that makes no new changes. Bound batches by what can be reviewed and recovered together.
3. Check skipped and unexpected files. Compare behavior before and after. For migrations, keep old readers working until the last consumer moves.
4. Recheck the shared assumption if two attempts fail. Pause only the affected step if the live state contradicts the plan.

For a handoff, record the revision, completed batches, unresolved exceptions, decisions with reasons, evidence and the next safe action. Keep it in the reply unless the user requested files.

---
Adapted from `principle-sequence-verifiable-units`, `principle-build-the-lever`, `principle-outcome-oriented-execution`, and `principle-subtract-before-you-add`, and the decision log from `show-me-your-work` (pstack, MIT). See `../THIRD_PARTY.md`.
