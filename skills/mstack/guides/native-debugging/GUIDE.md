---
name: native-debugging
description: Debug a native binary. A crash, a hang, a memory fault or corruption, undefined behavior in C, C++, unsafe Rust, or Swift; choosing a sanitizer, Valgrind, rr, or a scripted debugger session; missing symbols.
---

# Debugging a native binary

Read `references/native-debug-loop.md`: state the fault, three hypotheses on different axes, the instrument for the class of fault, a scripted debugger session, missing symbols, and what counts as evidence.

- It narrows the general loop in the `debugging` module of `mstack`: reproduce the fault first, then choose the instrument.
- Prefer a scripted debugger run, such as `lldb --batch` or `gdb -batch`, to adding prints.
