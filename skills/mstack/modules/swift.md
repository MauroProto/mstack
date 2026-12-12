# Swift

Check `swift --version`, the target's language mode, deployment target and relevant build settings. Match the project's conventions. For a local edit with no Swift-specific decision, proceed directly to verification.

Open only the topic that applies. Follow a second link if the task crosses topics.

| Decision | Reference |
|---|---|
| Values, optionals, errors, protocols, generics, `some` and `any` | `../references/swift/types.md` |
| Architecture, API boundaries, access control, builders and macros | `../references/swift/architecture.md` |
| Actor isolation, reentrancy, data races, `Sendable` | `../references/swift/concurrency.md` |
| Structured concurrency, cancellation, callbacks and SwiftUI tasks | `../references/swift/tasks.md` |
| ARC, retain cycles, object lifetime, unsafe memory and interop | `../references/swift/memory.md` |
| Profiling, algorithmic costs, allocation and copying | `../references/swift/performance.md` |
| Swift Testing, XCTest, logging and LLDB | `../references/swift/testing.md` |
| Language migrations, feature availability and syntax changes | `../references/swift/migration.md` |

Build the affected target with its actual settings. Verify the behavior that changed. For a migration, also check callers of the public API.

---
Adapted from `write-swift` (emilkowalski/skills, MIT). Change: the fixed opening reply is removed. See `../THIRD_PARTY.md`.
