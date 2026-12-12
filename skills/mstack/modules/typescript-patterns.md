# TypeScript examples

Use the section that matches the decision in `typescript.md`. The examples are independent.

## States and exhaustive consumers

A failed request needs an error. A successful request needs data. Add a new branch and the switch should fail type checking until it handles it.

```ts
type ResultState =
  | { kind: "pending" }
  | { kind: "ready"; rows: string[] }
  | { kind: "failed"; message: string };

function label(state: ResultState): string {
  switch (state.kind) {
    case "pending": return "Loading";
    case "ready": return String(state.rows.length);
    case "failed": return state.message;
    default: {
      const unreachable: never = state;
      return unreachable;
    }
  }
}
```

If the value came from JSON, parse it before this function. A widened union or a cast could otherwise let an unexpected variant through.

## Runtime invariants

Here the input is a date and a duration in whole milliseconds. Zero is valid. Validate both endpoints, including the date range after addition. Store immutable timestamps so mutating the caller's Date cannot change the result.

```ts
function makeTimeRange(start: Date, durationMs: unknown) {
  const startMs = start.getTime();
  if (typeof durationMs !== "number" || !Number.isSafeInteger(durationMs) || durationMs < 0) {
    throw new RangeError("Expected a non-negative whole number of milliseconds");
  }
  const endMs = startMs + durationMs;
  if (!Number.isFinite(new Date(endMs).getTime())) {
    throw new RangeError("Invalid start or end date");
  }
  return Object.freeze({ startMs, endMs });
}
```

Validate the source format before converting it to a Date. If an API supports fractional units, choose its precision explicitly. Keep creation at the boundary.

## A type guard and a brand

Use the project's existing brand convention if it has one. A guard must check every condition the brand promises. This example defines a local ID format.

```ts
type AgentId = string & { readonly __brand: "AgentId" };
function isAgentId(value: unknown): value is AgentId {
  return typeof value === "string" && /^agent_[0-9]+$/.test(value);
}
```

For a complex payload, prefer an existing runtime schema. Derive the type from the parser or a generated contract. Handle invalid versions and decode failures explicitly. Preserve unknown fields only if the wire contract permits it.

## Non-empty collections

```ts
type NonEmpty<T> = readonly [T, ...T[]];

function hasFirst<T>(values: readonly T[]): values is NonEmpty<T> {
  return values.length > 0;
}

function first<T>(values: NonEmpty<T>): T {
  return values[0];
}
```

Use a non-empty type when the caller must establish that guarantee. For an ordinary lookup, returning `T | undefined` may be clearer.

## Configuration and arguments

```ts
interface Options {
  theme: "dark" | "light";
  columns: number;
}
const defaults = { theme: "dark", columns: 3 } as const satisfies Options;
```

For a simple lookup, `findUser(id)` communicates the intent. For two coordinates of the same type, `moveTo({ row, column })` makes a swap easier to spot. Preserve the existing contract unless changing it solves a concrete problem.

---
Adapted from `typescript-best-practices` (pstack, MIT). See `../THIRD_PARTY.md`.
