---
name: mstack
description: Engineering checks for bugs, tests, risky changes, review, measurements, migrations, published docs, Swift and TypeScript. Also Git recovery, Rust, native debugging, browser automation and Obsidian. Skip routine edits.
---

# mstack

Use `RULES.md` if the base rules are absent. Follow project conventions. Routine work needs only a check of the actual result.

- Failure → `modules/debugging.md`. Active outage → `modules/outage.md`.
- Test design or missing regression → `modules/testing.md`.
- Refactor, cleanup, migration safety or affected callers → `modules/change-impact.md`.
- Bulk migration or staged rewrite → `modules/long-work.md`.
- Benchmarks and model comparisons → `modules/measuring.md`.
- Code review, review feedback, unclear impact, hard rollback, permissions, money, shared or persistent state → `modules/closing.md`.
- Independent review on request → `modules/second-review.md`.
- Project verification skill → `modules/verify-skill.md`.
- API behavior, code history or a claim to verify → `modules/research.md`.
- Docs, commit messages and other published prose → `modules/prose.md`.
- Agent instructions or context cost → `modules/context-audit.md`.
- Swift semantics → `modules/swift.md`. TypeScript contracts → `modules/typescript.md`.

For Git recovery, native debugging, Rust, GIS, Playwright or Obsidian, use `TECH.md`. Commands in guides require the same permissions as direct actions.
