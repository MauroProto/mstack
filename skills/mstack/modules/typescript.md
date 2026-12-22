# TypeScript contracts

Match the compiler settings and the public conventions. A text change in TSX rarely needs a type change.

**Do not silence the checker.** A cast, `!`, `any` or `@ts-ignore` on the failing line hides a wrong type somewhere else. Fix the type at its source. Treat `as unknown as T` as a finding. A justified assertion is local and says which fact makes it true.

**Where the types lie:**

- `JSON.parse` and `response.json()` return `any`. Assign them to `unknown` and parse with the project's schema library. Check range, unit, sign and finiteness: `NaN` is a `number`.
- `list[i]` and `record[key]` leave out `undefined` unless `noUncheckedIndexedAccess` is on.
- Extra properties are rejected only in a fresh object literal. Through a variable they pass.
- `filter(Boolean)` does not narrow. `filter(x => x !== undefined)` does, from TypeScript 5.5.
- A callback declared as a method, `onChange(x: T): void`, accepts a narrower parameter even in strict mode. Declare it as a property: `onChange: (x: T) => void`.
- A brand or a type guard is only as true as its check. The compiler does not verify the body of an `x is T`.

**Shapes.** Fields that change together go in a discriminated union, not in several optionals. End its switches with `const unreachable: never = state`. `satisfies` checks without widening. Derive types from the schema or the generated contract instead of writing them again.

Check serialized forms and older clients when a public type changes. Run the project's own type check: `tsc file.ts` does not load `tsconfig.json`, and TypeScript 6 rejects it. Then exercise one valid and one invalid input at the boundary.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
