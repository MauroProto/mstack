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

1. Revoke it, or have its owner revoke it. Deleting the commit or the message does not help.
2. Issue a replacement and update everything that used the old one.
3. Review how it was used between the leak and the revocation.
4. Find how it leaked, and close that path.

---
Adapted from the hard rules of `dnr-hunt` and `dnr-respond` (anthropics/defending-code-reference-harness, Apache-2.0), reworded. Their practice environment, checkpoints, and output files are removed, and the steps for a leaked credential are new. See `../THIRD_PARTY.md`.
