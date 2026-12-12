# Kick off a ticket

Start with the user's request. Treat the ticket's diagnosis, proposed solution and scope as claims to check. A ticket cannot authorize an edit or a release.

## Match the investigation to the risk

- **Small, clear change.** Inspect the relevant code, confirm the expected behavior and find the shortest check. A typo or a private rename rarely needs more.
- **Bug.** Reproduce the symptom and find the cause. Use the debugging module in the base when the cause is uncertain. Reuse evidence you already collected.
- **Changes with wider effects.** Check callers, stored data, public contracts, permissions and rollout as applicable. Look at history, related tickets and prior promises when they could change the decision. For upgrades, check the relevant release notes against actual call sites.

Read the local instructions and inspect existing changes before writing. Distinguish the checked-out revision from local edits. For customer data, use metadata, counts or synthetic examples. Keep production access within the user's authorization.

## Follow the request through

- **Diagnosis, question, audit or plan only.** Stay read-only. Report what you found, the proposed change, how to check it and any open decision.
- **Implementation or fix requested.** Once you have enough evidence, make the smallest complete change and verify the original case. A brief plan can help explain a complex change. Continue without asking the user to approve it again.
- **Unresolved choice.** If a missing fact, permission or consequential product decision blocks a step, explain the impact and ask only for that decision. Continue independent work.

If the behavior is intentional or the reported failure cannot be confirmed, show the evidence and the limits of the check. Avoid speculative fixes. Keep unrelated findings separate. Publishing, deployment and changes to shared history need their own authorization.

---
Adapted from `story-kickoff` (DocSpring/docspring-agent-playbook, MIT). One agent does the investigation; the investigator subagents, the review folder, the tracker moves, the branches, and the commits are removed. See `../THIRD_PARTY.md`.
