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
