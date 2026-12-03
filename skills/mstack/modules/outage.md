# Production outage

For a service that is down, wrong, or degraded right now. The goal is to stop the damage first and find the cause after. For a suspected intrusion or a leaked credential, the `security` skill has its own steps.

Every change to production, and every message to customers or to a status page, waits for the user's go-ahead. You can draft them.

## 1. Declare the severity

Set the severity from what you can see is affected, not from how alarming the alert reads. Write down the level, the fact behind it, who set it, and the time.

| Level | When |
|---|---|
| SEV1 | A core flow is down or wrong for most users, or data is being lost or corrupted |
| SEV2 | A core flow is degraded, or down for some tenants or regions |
| SEV3 | A secondary flow is degraded, or a core flow has a workaround |

While the reach is unknown, declare the higher level, and lower it later with the measurement that justifies it.

## 2. Keep a timeline

Add entries and never edit one. Each entry is an observation (a metric, an error, a report), an action (a restart, a flag, a rollback), or a decision (a severity change, a mitigation chosen), with the time, who, and the reason believed at that time. A correction is a new entry that names the one it corrects. The timeline is the source for the review afterwards.

## 3. Mitigate before you diagnose

Ask what changed shortly before the onset: a deploy, a flag, a config, a migration, a dependency, the traffic. When a change precedes the onset, reverting it is the default first move. A database migration is the exception: it may have changed data that a revert cannot restore, so decide that case on its own.

A mitigation stops the damage; a fix removes the cause. Record each mitigation with what changed, where, whether it is temporary, and what will remove it. A flag turned off, traffic moved away from a region, a paused consumer, or a rollback to an old build is almost always temporary. A temporary mitigation that nobody wrote down becomes permanent.

## 4. Call it recovered only on a signal

Before you say it recovered, name the signal, the value that counts as healthy with its unit and window, the value observed, and when. A mitigation being applied is not recovery. If the dashboard or the logs are down too, the outage stays open.

## 5. Close

Close when recovery is on the record and every temporary mitigation is removed or listed as a follow-up with an owner. Then find the cause with the `debugging` module, starting from the timeline.

---
Adapted from `omh-live-incident-response` (rlaope/oh-my-hermes, MIT). The severity ladder, the timeline, mitigation before diagnosis, and recovery on a signal are reworded and shortened. The roles and the communication ledger are not included. See `../THIRD_PARTY.md`.
