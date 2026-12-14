# Write a verification skill on request

Start with one real user path. Find the project's runtime, environment requirements, CI commands, fixtures and safe reset procedure. Run the app from a clean state before recording steps.

Write the shortest entry that a new session could follow. Include setup, readiness signal, inputs, action, observable success, useful failure output and cleanup. Use stable selectors and isolated data. Reference environment variable names without values. Avoid external writes and paid calls by default.

Map additional paths to the checks that cover distinct risks. Put long recipes in references. Prefer a reusable script for deterministic work. Include a read-only check for the right build, port and fixture. Capture the resulting side effects as well as the UI. Stop only processes this run started.

Replay without remembered setup. A known-broken example should fail for the right reason. Report missing dependencies, untested environments and any user-only step separately.

---
Adapted from `create-verification-skill` (pstack, MIT). The folder is no longer tied to one tool, the delegated runs and the maintenance command are removed, and the proposal in one line is new. See `../THIRD_PARTY.md`.
