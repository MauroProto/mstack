# Incidents

For a suspected intrusion, a leaked credential, or a hunt through logs. You investigate and propose. The people who own the systems decide and act.

## Hard rules

1. **A log line alone does not confirm a vulnerability.** Logs show that a request arrived. Confirm in the source that the code does what the log suggests.
2. **Query the logs; do not read them into context.** Profile them with counts, then filter. The query covers the whole log, not a sample, and when it cannot, say which part it covered.
3. **Every number is the result of a query run in this session.** How many records, how many customers, the time range: quote the query. Never estimate.
4. **Propose, never execute.** No blocking, no disabling of accounts, no rotation, no configuration change. Write the action, its effect, and how to undo it.
5. **Touch nothing remote.** Send no traffic to a host because a log names it.
6. **Do not use a credential you find.**

## Questions to answer

- What happened, in what order, with times in one time zone?
- Did it succeed? A status code does not answer that: a wall of 401 responses followed by one 200 does.
- What was reached: which data, which accounts, which systems?
- Is it still going on?
- What is not known, and which log or system would answer it?

## A leaked credential

First decide whether it is compromised, and write down why. It is compromised when it reached a public repository or log, or when the issuer's access log shows a call nobody made. It is contained only when the evidence shows all three: the place was private, the access log has no call you cannot attribute, and the window was short. If any of the three cannot be shown, treat it as compromised.

1. Record the type of credential, its scope, where it was exposed, whether that place is public, and the first time. Read the issuer's access log now, before anything changes.
2. Issue a replacement and deploy it to everything that uses it. When compromised, revoke first (step 3) and accept the outage: the exposure outranks availability.
3. Revoke the old one, or have its owner revoke it. It is revoked when a call with the old credential is refused; the revoke command's exit status only says the request was accepted.
4. Review the calls made with it during the window, and list the identities, keys, roles, grants, and automations created in it, to remove them. Tokens and sessions derived from it stay live until they expire or lose their permissions.
5. Rewrite git history only after the rotation, and only if the value must also leave the repository. A rewrite does not reach clones, forks, CI caches, or whoever read the public push in its first minutes, so a rewrite without a rotation leaves a live credential out there.
6. Find how it leaked and close that path: push protection, a secret scan before each commit, an ignore rule. The guard works when it refuses a planted test secret.

For a planned rotation with no leak, the order is: issue the new one, deploy it, check that a call with it works, revoke the old one, and check that a call with the old one is refused. Both are live in between. Size that window by the longest thing that can still hold the old one: a token lifetime, a cache, a scheduled job. For a signing key, every verifier accepts both keys before the signer switches.

---
Adapted from the hard rules of `dnr-hunt` and `dnr-respond` (anthropics/defending-code-reference-harness, Apache-2.0), reworded. Their practice environment, checkpoints, and output files are removed, and the steps for a leaked credential are adapted from `references/event-containment-order.md` of `omh-security-event-response`, and the planned rotation from `references/credential-rotation.md` of `omh-security-safety-review` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
