# TypeScript contracts

Match compiler settings and public conventions. A text change in TSX rarely needs a type change.

- Parse external data from `unknown`. Reuse schemas and generated types. Validate ranges, units, sign and finiteness at runtime. An assertion cannot validate data.
- Model dependent fields with discriminated unions. Check exhaustive consumers and serialized forms. Keep independent options optional.
- Prefer narrowing and local, justified assertions. `satisfies` checks a static contract. Use `as const` for literal precision.
- Choose positional arguments or an options object based on ambiguity and the existing API. Avoid style-only rewrites.

See `typescript-patterns.md` for examples. Run the project type check and exercise valid and invalid boundary cases.

---
Adapted from `typescript-best-practices` (pstack, MIT). Changes: the telemetry rule and the pointers to other pstack skills are removed. See `../THIRD_PARTY.md`.
