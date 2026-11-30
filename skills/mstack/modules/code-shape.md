# Code shape

For new logic that holds state, branches a lot, or takes data from outside the program, and for designing a type, a function signature, or the replacement of an internal API. Skip it for a small edit inside code whose shape is already settled.

When the repo already has a pattern for the thing you are writing, follow that pattern.

## Data before logic

Decide the data shape before you write the logic. Write the core types first, list how each one is read and written, and pick the structure that fits the most common path. With the right structure, the code that uses it is short. A lookup loop, or two collections that you keep in step by hand, means the structure is wrong.

When a schema owns a shape (a database schema, an API description, a validator), derive the type from it. Do not write a second copy by hand.

## Parse at the boundary, trust inside

A boundary is where data enters the program: command-line arguments, config and environment variables, a file, a network response, a database row, a message from another process or another language.

- At the boundary, parse the raw data into a named domain type and reject what does not fit. Handle the error there.
- Inside, trust the type. Do not validate again, and do not check for a missing value that the type says is present.
- Keep transport and framework types, such as a request object or an ORM row, out of the signatures of your own logic.
- Put the business logic in functions that take and return domain values. The shell that reads the input and calls them stays thin.

Two tests. Is this data crossing a boundary right here? If not, the check is redundant. Can this be a function with no framework in it, which the shell calls? If yes, extract it.

## Make the wrong state impossible

- One value holds one state. A second boolean that must stay in step with the first, or a status string checked next to a flag, is a state machine written as loose fields. Write the states as one tagged union or enum, with the data that each state carries.
- When the same branch on a kind shows up in several files, move it into one map, registry, or union that every site reads.
- When two values share a primitive type and mean different things, such as a user id and an order id, give each its own type. Validate once, where the value is created.
- Handle every variant, and make the compiler or a failing default branch tell you when someone adds a new one.

Do not force it. Keep plain code when the shape is clear, local, and unlikely to grow. An abstraction that adds a layer and removes no branch and no invalid state is not worth having.

## Keep the reader's load low

A reader pays for two things: the layers between a question and its answer, and the state they have to keep in their head.

- Inline a layer that only forwards: a wrapper with one caller, an adapter with one implementation, a pass-through method.
- Shrink the scope of state. Prefer a return value to a mutation, a local to a field, a field to module state, and module state to a global. Derive a value instead of storing a copy that has to be kept in sync.
- State an invariant once, at the boundary, not in every consumer.

The test: can a new reader answer "where does this value come from?" and "what can change it?" in half a minute? If not, cut a layer or cut state.

## A new requirement in an existing design

A change that fits the current design stays small. When the requirement changes the design, do not bolt it on. Read every file the change touches, and ask what you would build if the requirement had been there from the start. Carry the change through every reference: types, tests, docs, and examples. Deliver it in steps that each leave the code working.

## Replacing an internal API

When nothing outside the repo depends on the old API, move every caller to the new one and delete the old one in the same change. Update the tests to assert the new contract, and delete the tests that only pinned the old internals. Do not keep a compatibility layer for callers you can change yourself.

When something outside the repo still reads the old contract, such as a deployed client, stored data, or another service, see `change-impact.md`.

---
Adapted from the `foundational-thinking`, `boundary-discipline`, `model-the-domain`, `type-system-discipline`, `minimize-reader-load`, `redesign-from-first-principles`, and `migrate-callers-then-delete-legacy-apis` principles (pstack, MIT). See `../THIRD_PARTY.md`.
