# Review the result

Routine edits need only a diff check and a real exercise of the changed path. For a review, uncertain impact or risky change, select checks by consequence. Keep audits read-only unless fixes were requested.

1. **Scope.** Compare the request, base revision, local edits and final diff. Trace affected callers and permissions. Verify the actual revision being tested.
2. **Evidence.** Exercise the original failure and a nearby success using isolated data. Inspect the resulting value or render. A green build or a previous screenshot alone cannot prove behavior. Check the observer too.
3. **Relevant risks.** For persistence, save two values then reload. For shared state, retry after interruption and race two writers. For access control, use authorized fixtures for both allowed and denied cases. For migrations, check old readers, data recovery and rollback. Check public exports from the distributed artifact.
4. **False success.** Inspect removed assertions, skipped tests, relaxed thresholds, new bypasses and exit statuses. Show the regression that a test catches. Verify source and generated outputs together. Clean up only your temporary probes.

For each finding, give the concrete trigger, impact, file location and reproduction. Prioritize consequential defects. Recheck review feedback independently. State what passed and what remains unverified.

---
Adapted from getsentry/skills (Apache-2.0), pstack, agent-skills, superpowers, code-review, ponytail, oh-my-hermes, openclaw (MIT), and Factory reviews with permission. Shortened for mstack 0.5.0. See `../THIRD_PARTY.md`.
