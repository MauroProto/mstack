---
name: rust
description: Rust work. Ownership and lifetimes, errors and the public API, async and concurrency, command-line binaries, dependencies and the cargo checks, and when `unsafe` or FFI calls for Miri and sanitizers.
---

# Rust

| When | Read |
|---|---|
| Ownership, errors, async, a CLI binary, dependencies, the list of cargo checks | `references/rust-discipline.md` |
| The change adds or touches `unsafe`, FFI, raw pointers, or `transmute` | `references/ub-escalation.md` |

Check the trigger at the top of `ub-escalation.md` first. It decides whether Miri and the sanitizers are part of the checks.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
