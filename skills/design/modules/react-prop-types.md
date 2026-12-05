# Prop types that match the real calls

For a React component whose props were widened for stories, tests, or mocks, and now allow states the application never enters. On request. It applies to components that the repo owns and uses inside itself. In the public API of a published library, an optional prop is part of the contract: do not narrow it without the owner.

1. **Find every call.** Search for the imports and uses of the component, of its exported prop type, and of the child components it passes props to. Sort the calls into live code (routes, wired components, providers, hooks, package exports) and support code (stories, tests, fixtures, mocks, demos). Only live code decides the contract. Do not choose a target from a story alone.
2. **Classify each prop.** Required: every live call passes it. Optional: at least one live call omits it, and the omission is a real state. Removed: no live call uses it. Nullable is not optional: a prop that is always passed and can be empty is `item: Item | null`, not `item?: Item`.
3. **Tighten the exported type, then the children.** A child that takes an optional handler only because the parent was loose gets a required one. A control that always renders requires the handler that makes it work: no `onRename?.()` behind a visible menu item.
4. **Derive the types from the live code** instead of writing them again: `Parameters<typeof fn>[0]`, `ReturnType<typeof fn>`, `Extract<Union, Shape>`, `React.Dispatch<React.SetStateAction<T>>`. Give `useState` its type when inference would widen it.
5. **Remove the fallbacks that only served the wide type:** `items ?? []`, `count ?? 0`, `handler && ...`.
6. **Change together the components that share the type.**
7. **Let stories and tests adapt.** Give them realistic handlers and state, with a helper in support code when the setup is long. Do not loosen the type again to shorten a test.
8. **Run the type check** of the changed package and of each package that uses the component, with the repo's own command.

Report the components you narrowed, the live calls that justify each change, the support code you updated, and the result of the type check.

---
Adapted from `narrow-react-prop-types` (humanlayer/skills, MIT): the classification of props by their live calls, the order of the work, and the list of fallbacks, reworded and shortened. The limit to components the repo owns is added. See `../THIRD_PARTY.md`.
