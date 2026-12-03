# Security model of a repo

A short model of what the system protects and from whom. A review without one reports whatever looks dangerous. With one, it reports what breaks a boundary that matters here.

Give the model in the chat. Save it as `THREAT_MODEL.md` only when the user asks. Never write it into `SECURITY.md`: on GitHub that file is the public disclosure policy. If the repo already has a model or security guidance, use it and say where it disagrees with the code.

## What it contains

- **System.** What it does, who uses it, how it is deployed and exposed. Keep production apart from admin and release workflows and from tests and examples.
- **Assets.** The data, identities, privileges, and integrity guarantees worth protecting.
- **Boundaries.** For each: who is on each side, what data or authority crosses, and the control that enforces it, with the file and line.
- **The state of each control**: in place, planned, or not verified. Not verified is the default: a diagram that shows a control is not the control. Only configuration you read or a security test that passes moves it to in place. Name the test, and what it observes failing when the control is removed; a test that still passes with the control deleted tests nothing.
- **Attackers.** What each one starts with (anonymous, a signed-in user of another tenant, a contributor who can open a pull request) and what they do not have.
- **Invariants.** Properties that must always hold: tenant isolation, authorization before mutation, bounded parsing, failing closed.
- **Assumptions and open questions.** What you were told and could not check in the code.

## How to build it

Follow a few representative inputs from the real entry points through the controls to the operations they reach. Use the callers and the behavior, not keyword matches.

- A route that appears only in a test or in deleted lines may no longer be served. Check.
- For a library, say which protections it enforces by default and which the caller must turn on.
- For workers, extensions, and tool APIs, separate the operations that exist from the authority the caller really has. Do not invent isolation between two actors with the same authority.
- When configuration or deployment changes a boundary, trace the setting to the code that reads it. A directory name or a mount label is not a control.

Mark each fact as read in the code or stated by the owner. Every owner statement that changes a likelihood goes into the open questions.

## A threat is not a vulnerability

If fixing one line makes an entry disappear, it was a vulnerability. "An attacker runs code through untrusted media parsing" still stands after every known bug is fixed; "`parse.c:412` does not check the chunk size" does not. The model lists threats. A known vulnerability appears only as evidence that a threat is likely.

## With the owner

When the owner is there, ask in this order, one question at a time, and ground each answer in the code where you can:

1. What are we working on?
2. What can go wrong?
3. What are we going to do about it?
4. Did we do a good job?

Review the model when permissions, boundaries, or the deployment change.

---
Adapted from `threat-model` and its reference, and the policy sections of `define-security-policy` (openai/codex-security, Apache-2.0), and from `threat-model` (anthropics/defending-code-reference-harness, Apache-2.0): the litmus test and the four questions, which are Shostack's. Shortened and reworded; the caches, schemas, scan artifacts, and reviewers are removed, and the destination file is changed. The state of each control and its test are adapted from `references/threat-model-method.md` of `omh-application-threat-model` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
