# Kick off a ticket

For a ticket or a bug report, before the first line of code. A review finds problems after the code exists, when fixing them means rework. This is the same investigation, done first.

**Short path.** A change with no effect on behavior, stored data, contracts, security, or rollout (a typo, a comment, a rename inside one file) needs none of this. Make it and run the check that covers it. If it turns out to affect behavior, come back here.

You do the investigation yourself, read-only. Record the commit you read (`git rev-parse HEAD`), whether the tree has uncommitted changes, and the comparison base. Every `path:line` you cite refers to that commit.

## 1. The ticket is a hypothesis

List every factual claim in the ticket: paths, causes, "only affects X", "already fixed". Check each one against the code and record which held. Tickets go stale, and many are written from a symptom.

## 2. Sweep the context

- **History.** `git log -L` and `git blame` on the code you expect to touch. Was it made this way on purpose?
- **Related tickets**, including closed ones: earlier attempts at the same fix, duplicates.
- **Promises.** Places where someone told a customer or another team how the feature behaves today: docs, support replies, API specs. A cleanup folded into a fix can break a promise.
- **Local rules.** The nearest `AGENTS.md` or equivalent for each directory you will change.

## 3. Investigate the areas that apply

| Area | Question |
|---|---|
| Root cause and reach | Is the ticket's diagnosis right? Which callers and entry points reach this code (web, API, jobs, scripts, migrations, clients)? Does the same class of bug exist elsewhere? |
| Existing data | What do stored rows, files, and caches look like today? Are some already wrong? Does the fix need a repair? |
| Behavior contracts | Who relies on today's behavior: the public API, clients, stored client state, webhooks, docs? |
| Test plan | Which tests cover the area? For each new test: what it proves, at which level, and the concrete way it fails on the parent commit. |
| Failure, security, performance | Only when the ticket touches external calls, auth, billing, deletion, or large tables. |

Size it to the risk. A small behavior fix gets one written pass over root cause, contracts, and tests. For a dependency or runtime upgrade, the investigation is the release notes of each version in the jump plus your call sites for each risky change.

Read metadata and counts only, never the contents of customer records. A question for production is written as a bounded read-only query and handed to the user to run.

## 4. Hand back a plan

The investigation can end without a plan. "This is expected behavior", "the report does not reproduce", and "the fix is too risky without a decision" are complete results: give the evidence and stop. Otherwise hand back:

- the verified root cause, and which of the ticket's claims were wrong;
- the change, as the smallest complete one: every place it must reach, nothing the ticket did not ask for;
- problems found elsewhere, each with a recommended next step, for the user to decide;
- the test plan from step 3;
- the judgment calls, marked: product direction, wider scope, customer impact, anything that needs production access. Everything with a clear answer gets a default and is not asked.

Stop here. Build when the user says so. When a later step changes something the user decided, raise it at that step.

---
Adapted from `story-kickoff` (DocSpring/docspring-agent-playbook, MIT). One agent does the investigation; the investigator subagents, the review folder, the tracker moves, the branches, and the commits are removed. See `../THIRD_PARTY.md`.
