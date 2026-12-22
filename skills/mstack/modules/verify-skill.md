# Write a verification skill on request

A project skill that tells any agent how to start this app, use it as a user does and capture proof. Its reader has never seen the app and opens it in the middle of a task.

If the checkout does not start, fix that first or report where it fails. A skill written against a broken base teaches wrong steps.

Write it as `verify-<app>/SKILL.md`, where the project's agent reads skills:

- **Launch.** The exact command, ports, variable names without values, seed data, and the sign that it is ready. Ready means usable from an empty data directory: a health check can pass while migrations are still running.
- **Doctor.** One read-only check: is it up, is it this build, is the port ours, is the sign-in valid.
- **Drive.** The real selectors and commands. Use the repo's browser tests or endpoints before a generic driver. Prefer labels, data attributes and routes over coordinates.
- **Evidence.** The user's path, not an internal setter. Capture the action, the resulting state and the side effects: rows, files, messages. Say what a dry run really skips.
- **Isolation.** Whether two instances can run side by side. If not, refuse to drive one that somebody else is using.
- **Cleanup.** Stop processes by the id you started, never by name. Keep the evidence.

Add one short file for each of the three to five features a user reaches most: how to get there, how to drive it, and the end state that proves it works. Write a missing fixture down as a known gap.

Then follow your own skill from a clean state: launch, doctor, one feature, cleanup. A known-broken case must fail. A skill that was never run is a draft. Report what a stand-in, such as a container, did that the real target will not.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
