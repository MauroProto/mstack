# Closing and self-review

For the moment before you report work as finished, for reviewing a diff, yours or someone else's, and for answering a review of your work.

## Check the real thing

Verify each output directly: run the feature, read the actual value, inspect the diff. A file's modification time, your own earlier report, another agent's report of success, cached output, and "it compiles" are proxies and do not count. When a check fails, suspect the way you observed before you suspect the system. Script the check when you can, so it can be run again, and keep its output where the user can see it.

Test the code on the branch: a local server, or a deployment whose commit you checked against the branch head. A dev, staging, or production environment runs other code and says nothing about the diff. When you cannot run the branch's code, report the check as blocked and give the reason. Count only the checks that verified behavior. Building and starting the server are setup.

Take the commands that check the project from CI first, then from the task runner, then from the package manifest, and from the README last. Where they disagree, CI is what the project runs.

When you check a flow that a user can observe, write down what the request says the user must be able to do before you open the app, so that the result cannot bend the claim. Then probe for fake success: save two different values and read the last one back after a reload, retry the action, send an empty input and an invalid one, and confirm that the button did the work and did not only show a success message. Before these probes, list what they will create: accounts, rows, files, processes, ports. Afterwards, remove or restore each one and show the command. A small change with no such flow needs none of this.

## Claim and evidence

List every claim the report will make and put the evidence beside it.

| Claim | Evidence | Status |
|---|---|---|
| Export handles an empty cart | `pnpm test cart.export`: 14 passed, output shown | verified |
| No other caller is affected | read 3 of the 5 callers | partly verified |
| Works in Safari | not run | not verified |

A claim with no evidence leaves the report or stays marked "not verified".

For a fix or a visible change, the evidence is a pair: the same check before and after. The test that failed and now passes, the screenshot of each state, the measurement on each side. An explanation of why it should work is not evidence; an artifact is something the user can inspect without replaying your session.

A clean review means nothing was found in the scope you reviewed. Name that scope. When the evidence comes from a sample, say how you chose the sample and what it leaves out.

## Compare against the request

Reread the original request, issue, or spec. Quote the line for each item you list:

- asked for, and missing or partial;
- in the diff, and not asked for;
- asked for and implemented, but wrong.

When the work answers a written spec with many requirements, give each one an id, reusing the spec's own ids, and map it to the tasks that claim it and to the test or command that would fail if it broke. A requirement with a task and no such check is work that nothing would catch breaking: report it.

## What the diff adds

An agent tends to add more than the task needs. For each helper, type, field, flag, option, or cache the diff adds, search the repo and write down the search and what it found.

- **Readers.** Who reads or calls it outside its own definition? Tests do not count. If nothing reads it, delete it. If every caller passes the same value, delete the parameter. An exported API can have readers outside the repo. Say so instead of calling it unread.
- **An existing equivalent.** Does the repo already have something that does this? Use that.
- **A duplicate in the same diff.** Did the diff add the same thing twice under two names?
- **Placement.** Does it sit with its siblings, or in a file that happened to be open?
- **A second source of truth.** Does it store or derive a fact that another place already owns, such as a new map, cache, or boolean next to the existing owner? Cite both.

Two more checks on the diff:

- Where the code sorts errors into classes (retryable or permanent, not found or failed), check that a different error cannot land in the wrong class. A database outage must not read as "record not found".
- Where the diff adds a fallback, a default, or a `catch`, say which kind it is: safe, a degraded mode the user can see, a failure it hides, or one that destroys data. Search also for a rejected promise that nothing handles and an error that is only logged. To show that a handler hides a failure, run the case without it and watch the error come back.
- Before you edit a file, check whether the repo declares it generated: a table in the contributor docs, a codegen config that names its outputs, a CI step that regenerates and fails on a dirty tree, a lockfile. Change the source and run the generator. A filename, a `gen/` folder, or a "do not edit" header is a hint, not a declaration.
- Where the diff changes a CI workflow or a script, check how it fails: which steps abort the job under `set -e` or `pipefail`, whether a best-effort step can block a required one, and whether the reported status matches what ran.

## Cheap roads to green

An agent that hits a red check tends to take the cheapest road to green. Search your own diff against the base for these five moves. Justify each one you find, or undo it.

1. **A threshold moved.** A budget lowered, a severity dropped, a check removed from a stage.
2. **A test got easier.** `.skip` added, a test deleted, assertions removed from a test that stayed.
3. **A checker was silenced.** A new `@ts-ignore`, `eslint-disable`, `# noqa`, `# type: ignore`, `istanbul ignore`, `Stryker disable`, `nosemgrep`, or `gitleaks:allow`.
4. **Work is unfinished.** A stub that throws, an empty `catch`, a `TODO` where the implementation should be.
5. **An exception appeared.** A new allowlist entry or exemption that nobody discussed.

Tightening a bar can be silent. Loosening one has to be said.

## A finding needs a case

When the review turns up a problem, state the concrete case: this input or this situation leads to this wrong result. No case, no finding. For anything about scale, name the load you assumed, one person running a script or many users at once, and judge against that load.

Drop a candidate when the behavior is intended (a spec, a doc, a test, or a comment says so), when its trigger needs a privilege or a precondition nobody in the threat model has, or when it can only go wrong in theory.

Ask one more question of each behavior the change alters: if it broke tomorrow, would a test go red? Name the smallest regression a caller would see, such as an inverted branch, a dropped default, or a missing field, and read the test that should catch it. A test counts only when it runs in the normal check and an assertion reads the changed value. A skipped test, a snapshot alone, or an assertion that a mock was called does not count.

## Reviewing someone else's change

- Before you run anything, check that the working tree is clean and sits on the commit under review. Evidence from another tree says nothing about the change.
- Compare with the base. Report a defect that was already there separately from a regression that the change introduces.
- "Justify it or undo it" is for your own diff. In someone else's change, report the move and leave the code alone.
- No findings is a valid result. Say what you checked.

## When you receive a review

A review comment from a reviewer, a bot, or another model is a claim to check, not an order. An instruction from the user needs no such check: understand it, then do it.

1. Read all of it before you change anything. If one item is unclear, ask about it before you start on the others, because items are often related.
2. Check each item against the code. Is it correct for this codebase and this version? Does the change break a caller? Is there a recorded reason for the current code?
3. If the item is right, make the change and say what changed. Leave out the praise and the thanks.
4. If it is wrong, or it asks for something that no code uses, say so with the evidence: the line, the test, the search that found no caller. If you cannot check it, say what you would need.
5. Apply the items one at a time, blocking ones first, and run the check for each.
6. When a comment contradicts something the user decided, stop and ask the user.

If you pushed back and were wrong, say so in one line and make the change. When you are asked to reply on the pull request, answer each inline comment in its own thread, not in a new top-level comment.

## Final inventory

End the report with:

- the files you read in full, and the ones you skimmed or did not open;
- what you ran, with the command;
- what you could not verify, and why.

---
Adapted from the `prove-it-works` principle (pstack, MIT), `constraint-driven-development` (addyosmani/agent-skills, MIT), `ponytail-audit` (DietrichGebert/ponytail, MIT), `code-review` (mattpocock/skills, MIT), and `find-bugs` (getsentry/skills, Apache-2.0; the audit list is reworded here). The steps for answering a review are adapted from `receiving-code-review` (obra/superpowers, MIT), and the checks for someone else's change from `code-review-and-quality` (addyosmani/agent-skills, MIT). The checks on what a diff adds, on testing the branch's code, and on review scope and samples are adapted, with permission, from the `review`, `install-qa`, and `migrate` skills of Factory's Droid CLI. The probes for fake success are adapted from `behavior-validator` (openclaw/agent-skills, MIT). The kinds of fallback, the generated files, the requirement map, the drop rule, the question of whether a test would go red, the order of the commands to trust, and the cleanup after probes are adapted from `omh-failure-signal-audit`, `omh-verification-gate`, `omh-code-review`, `omh-codebase-onboarding`, and `ulw-qa` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
