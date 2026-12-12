# Migrating an existing codebase to Swift 6

The order matters, and mixing steps is how migrations stall.

1. **Build with the new compiler first.** Source compatibility means this should just work, in Swift 5 mode.
2. **Per target, enable complete concurrency checking** (Swift 5 mode + all Swift 6 warnings). Start with the **UI/app layer**, not the frameworks below it — much of it is already main-actor-annotated by the SDK, so the fix rate is high.
3. **Fix the warnings, cheapest first.** Expect hundreds of warnings from a handful of root causes: `var` globals that should be `let`, free functions that belong on `@MainActor`, one public struct that needs `: Sendable`. A single line can clear dozens.
4. **Flip the target to the Swift 6 language mode** to lock the work in.
5. **Move to the next target and repeat.**
6. **Refactor afterwards, separately.** Never combine a significant refactor with enabling data-race safety — you'll have to back out both.

Check the affected targets and their consumers after each step. Keep project-wide isolation changes separate and review them with the user. Avoid globally weakening diagnostics to hide a failed migration.

## Modern syntax you should be using

Choose syntax that the deployment target, compiler and project conventions support.

Rows marked ⚠ need a toolchain check. Verify the language mode, SDK availability and package versions before applying any of these examples.

| Instead of | Write | Since |
|---|---|---|
| Nested ternaries; an immediately-called closure to initialize a `let` | `if`/`switch` **expressions** | 5.9 |
| Overloads for 1, 2, 3… arguments | **parameter packs** (`each T`), and `for` over a pack | 5.9 packs; 6.0 iteration |
| `ObservableObject` + `@Published` on every property | **`@Observable`** | 5.9 |
| Polling an object for changes | **`Observations { ... }`** — an `AsyncSequence` of transactional updates | 6.2 |
| `NotificationCenter` with stringly-typed `userInfo` | concrete notification types (`MainActorMessage` / `AsyncMessage`) | 6.2 |
| `Process` + pipes for scripting | the **Subprocess** package (`AsyncBufferSequence.strings()` for line-by-line output) | 6.2+  |
| Hand-rolled string index math | **Swift Regex** — literals for brevity, `RegexBuilder` for structure | 5.7 |
| `[String]` of fixed size in a hot path | **`InlineArray<N, T>`** | 6.2 |
| `withUnsafeBufferPointer` | **`.span`** / **`.bytes`** (`RawSpan`) / `OutputSpan` | 6.2 |
| Manual `Task.isCancelled` juggling to finish a write | `Task` **cancellation shield** (SE-0504) | 6.4 ⚠ |
| Rebuilding a dictionary by hand to use the key | **`mapKeyedValues`** | 6.4 ⚠ |
| `@available(iOS ..., macOS ..., tvOS ..., watchOS ..., visionOS ...)` | **`@available(anyAppleOS ...)`** | 6.4 ⚠ |
| `Rocket.SaturnV` when a type shadows a module | **module selector** `Rocket::SaturnV` | 6.3 |
| Blanket "warnings as errors" | **`@diagnose`** per declaration / warning group | 6.4 ⚠ |
| `@unchecked Sendable` because of a `weak var` | `weak let`; or state non-sendability with **`~Sendable`** | 6.4 ⚠ |
| Manually parsing binary formats with pointers | **Swift Binary Parsing** (`ParserSpan`, overflow-checked parsing initializers) | 6.2 |
| Awkward test function names | **raw identifiers**: `` @Test func `fruits have a tropical climate`() `` | 6.2 |

Also worth knowing: **Swift Regex parsers compose with Foundation's real parsers** (`.date(...)`, `.currency(...)`) — never hand-roll date or number parsing inside a regex. Make the locale explicit rather than inheriting the system's. And use `NegativeLookahead` or `Local` (atomic groups) to stop a pattern backtracking across a whole input.

---
Adapted from `write-swift` (emilkowalski/skills, MIT). See `../../THIRD_PARTY.md`.
