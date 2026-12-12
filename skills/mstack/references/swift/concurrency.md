# Actor isolation and suspension

Check the compiler, language mode, default actor isolation and enabled features for this target. Follow the existing architecture. Avoid changing build settings for an isolated fix.

- Keep UI mutations on the main actor. Move expensive CPU work away from the UI when profiling shows a problem. Use an actor to protect shared mutable state when ownership cannot be local.
- An async call can suspend. It does not guarantee background execution. With `NonisolatedNonsendingByDefault`, a nonisolated async function can remain on the caller's actor. Check the target before relying on that behavior.
- Where supported, `@concurrent` on an async function requests execution on the concurrent executor. Check how inputs and outputs cross isolation boundaries.
- Leave state consistent before suspension. Recheck assumptions after resuming. Avoid holding locks across an `await`.

### Actor reentrancy

An actor serializes access to its isolated state. Other work can run while a method awaits a result. Two callers might both miss a cache and start the same download.

Keep related mutations in a synchronous isolated operation. Deduplicate in-flight requests or recheck the cache after suspension. If order matters, express that order explicitly and test a reversed completion sequence.

## Sendable and sharing data

`Sendable` marks a type safe to share across isolation domains. The compiler checks it at every task and actor boundary.

- Structs and enums can infer `Sendable` when their stored values are sendable and their visibility allows it. This includes public `@frozen` value types. For a public non-frozen struct, declare the conformance explicitly when the API guarantees it. Freezing layout changes the API contract. Do not add `@frozen` to silence a diagnostic.
- **Actors and `@MainActor` classes are implicitly `Sendable`**, because their state is isolated.
- A class with mutable state needs a safe owner. A `nonisolated` annotation alone does not make an instance safe to share.
- Region-based isolation may allow transfer of a disconnected value when the sender stops using it. Check all aliases and let the compiler verify the transfer.
- Closures capture state too. Only mark a function type `@Sendable` if it genuinely crosses domains.
- **`@unchecked Sendable` is a promise the compiler can't check.** Reserve it for types with real internal synchronization (a `Mutex`, a lock). Same for `nonisolated(unsafe)` on a global — last resort, not a warning silencer.

**When you hit a data-race error, work down this list:**

1. **Don't share it.** Move the shared object into a local so each concurrent job gets its own instance. (This is the fix for the overwhelming majority of real errors.)
2. **Make it a `Sendable` value type**, so "sharing" is really copying.
3. **Isolate it to an actor** — the main actor, or your own.
4. Only then reach for `Mutex`/`Atomic` from the `Synchronization` module (store them in `let` properties), or `@unchecked Sendable`.

**Global and static variables are the most common source of errors.** In order of preference: make it a `let`; put it on `@MainActor`; wrap it in a `Mutex`; `nonisolated(unsafe)`. Note globals in Swift are initialized lazily _and_ atomically — unlike C.

**Bridging callbacks.** Confirm the actual isolation guaranteed by the callback. Hop to the owning actor when appropriate. Only use `MainActor.assumeIsolated` when the contract already guarantees it. Violating that assumption traps. Track any temporary `@preconcurrency` workaround through migration.

### Check the public API in Swift 6 mode

```swift
@frozen public struct Reading { public let value: Int }
func requiresSendable<T: Sendable>(_ type: T.Type) {}
func check() { requiresSendable(Reading.self) }
```

Type-check this small module with `swiftc -swift-version 6 -strict-concurrency=complete -typecheck`. Removing `@frozen` should make this check fail until the public struct declares `Sendable`.

---
Adapted from `write-swift` (emilkowalski/skills, MIT). See `../../THIRD_PARTY.md`.
