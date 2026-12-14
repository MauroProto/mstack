# Test the behavior

Choose the smallest public boundary that exposes the mistake. A good test fails when behavior breaks and survives an equivalent refactor. Derive expectations from the requirement or a worked example.

- For a bug, reproduce the failure on the old code first. Assert the correct error, state or effect. Apply the fix and rerun alongside the nearest case that should still pass.
- Cover separate risks independently. Avoid duplicating checks across layers. Preserve assertions unless the contract changed.
- Use real code through the boundary under test. Mock only effects outside it. Preserve the fields and failure behavior the real dependency provides.
- For async work, wait for observable completion with a timeout. Use fixed delays only when timing itself is the contract.
- When a durable test would require disproportionate infrastructure, run a focused reproduction. Report what it proves and what remains uncovered.

---
Adapted from pstack, mattpocock/skills, tt-a1i/archify, superpowers and openclaw (MIT). Shortened for mstack 0.5.0. See `../THIRD_PARTY.md`.
