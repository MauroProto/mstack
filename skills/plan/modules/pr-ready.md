# Is the PR ready?

For an open pull request that is not mergeable yet. Two things block it: a stale base or red CI, and open review threads. No feature work and no drive-by fixes here.

Watching a PR does not authorize merging it. Push, resolve threads, and request reviews only when the user asked you to fix the PR; otherwise report what blocks it.

## Read the state

- **CI is green for which commit?** Compare the SHA the checks ran on with the current head. Green on an older commit says nothing.
- **A skipped check is not a pass.** A check that did not run (a draft, a fork, a path filter) can show green or neutral. Read its title and body.
- **Review threads, all pages.** List unresolved inline threads and review bodies, following pagination to the end. A bot comment that explains how to request a review is not a review.
- **A partial log is not a pass.** Require the runner's completed summary.

## When asked to fix it

1. Check that your checkout is on the PR's head commit before you touch anything.
2. Update from the base by merging it into the branch, so that no force push is needed. Rebase only where the repo's rules ask for it. Never force push; if the remote diverged from what you have, stop and report.
3. Resolve a conflict by reading what each side intended. If it needs a product decision, abort the merge and ask.
4. Fix only failures that this branch causes. A failure unrelated to the change is reported, not patched: show it is unrelated by showing the same failure on the base branch. Do not delete or skip a test to get to green.
5. For each review comment, see "When you receive a review" in the base's `closing.md`: check it against the code, fix it or answer with evidence. Do not resolve a maintainer's thread without a fix or their explicit agreement.
6. After each push, query the forge again. Repeat until nothing blocks, or only what the user agreed to defer.

Report: the head SHA, the state of each required check on that SHA, the threads still open, and what you changed.

---
Adapted from `pr-ready` (OutThisLife/brooklyn-skills, MIT), cut down to the general rules. The rules for fixing a PR are adapted, with permission, from the `fix-pull-request` skill of Factory's Droid CLI. See `../THIRD_PARTY.md`.
