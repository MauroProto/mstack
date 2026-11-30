# Module design

For designing a module or an interface, and for restructuring code where understanding one thing means reading many small pieces.

## Words

Use these the same way every time.

- **Module**: anything with an interface and an implementation. A function, a class, a package.
- **Interface**: everything a caller must know to use the module correctly. That is the signature and also the invariants, the order of calls, the error modes, the required configuration, and the performance.
- **Depth**: how much behavior a caller gets for each thing they have to learn. A deep module puts a lot of behavior behind a small interface. A shallow one has an interface nearly as complex as what is inside.
- **Seam**: the place where the interface lives, where behavior can be changed without editing the callers.
- **Adapter**: a concrete thing that fills an interface at a seam.

## Tests for a design

- **Deletion test.** Imagine the module deleted. If the complexity disappears, it was a pass-through. If it reappears in every caller, the module earns its place.
- **The interface is the test surface.** Callers and tests cross the same seam. If a test needs to reach past the interface, the module has the wrong shape.
- **One adapter is a hypothetical seam; two is a real one.** Do not add a seam until something really varies across it. Production plus a test stand-in counts as two.
- **One owner for each piece of state**, and one supported way to do each task.

## Sketch it twice

Before you write code, trace every system the change touches. Then sketch two shapes that are really different: the types, the signatures, and where the seams are. Useful opposites: the smallest interface (one to three entry points) against the one that makes the most common caller trivial. For each sketch write the interface, one usage example, what it hides, and where it is thin. Pick the one where callers need to know least, and say why. Show both to the user when the choice is not obvious.

## Deepening shallow modules

Classify what the cluster depends on. The class decides how it is tested across the seam.

| Dependency | How to deepen |
|---|---|
| In-process: pure computation, memory | Merge the modules and test through the new interface |
| Has a local stand-in (an in-memory database or filesystem) | Test with the stand-in. No port at the external interface |
| Your own service across a network | A port at the seam, an HTTP adapter in production, an in-memory adapter in tests |
| A third party you do not control | Inject it as a port; tests supply a fake adapter |

Write the new tests at the deepened interface. An old test on a shallow module is retired only when a test at the new interface catches the same failure. Check that by breaking the behavior once.

## In a diagram

Group the nodes by process or deployment unit. Each arrow stands for one call that a reader can find in the code: name it.

---
Adapted from `codebase-design` (mattpocock/skills, MIT) and `architect` (pstack, MIT). The parallel sub-agents of "design it twice" are replaced by two sketches from one agent, and the rule for retiring a test is tightened. See `../THIRD_PARTY.md`.
