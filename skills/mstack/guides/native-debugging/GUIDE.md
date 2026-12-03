---
name: native-debugging
description: Debug a native binary. A crash, a hang, a memory fault or corruption, undefined behavior in C, C++, unsafe Rust, or Swift; choosing a sanitizer, Valgrind, rr, or a scripted debugger session; missing symbols.
---

# Debugging a native binary

Read `references/native-debug-loop.md`: state the fault, three hypotheses on different axes, the instrument for the class of fault, a scripted debugger session, missing symbols, and what counts as evidence.

- It narrows the general loop in the `debugging` module of `mstack`: reproduce the fault first, then choose the instrument.
- Prefer a scripted debugger run, such as `lldb --batch` or `gdb -batch`, to adding prints.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
