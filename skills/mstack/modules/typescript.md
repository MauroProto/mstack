# TypeScript

Use this for a type decision, an external data boundary or a changed contract. For a text or CSS edit in a TSX file, keep the existing types. Follow the project's compiler settings, lint rules and public APIs.

## What to protect

- **External input.** Start with `unknown`. Validate shape and business constraints at the boundary. Reuse an existing schema or parser and derive the type when practical. An assertion cannot check runtime data.
- **States.** If fields must change together, use a union with a clear discriminant. Check exhaustive consumers when adding a variant. Use optional fields for independent options.
- **Contracts.** Check callers, serialized values and compatibility. Reuse generated types when they describe the same concept. A public type should express what callers may rely on.
- **Invariants.** A tuple can guarantee a first item. A numeric duration still needs validation for sign and finiteness. Use a checked constructor or a brand when passing the wrong value could cause harm.

## Where to use judgment

Keep local conventions for interfaces, aliases, guards and parameters. Positional arguments work for short, obvious calls. An options object helps when arguments are easy to swap or evolve independently. Leave working APIs alone for a style-only preference.

Prefer narrowing. If a library boundary requires an assertion, keep it local and document what makes it valid. `satisfies` checks static compatibility. Use `as const` when literal precision and readonly properties matter.

Read the relevant example in `typescript-patterns.md` only when needed. Run the project's type check and exercise the changed path with valid and invalid input as applicable.

---
Adapted from `typescript-best-practices` (pstack, MIT). Changes: the telemetry rule and the pointers to other pstack skills are removed. See `../THIRD_PARTY.md`.
