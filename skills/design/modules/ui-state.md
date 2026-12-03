# State in a user interface

For writing or reviewing the state of a component or a screen: flags that multiply, effects that copy data, data from a server, an optimistic update. Work the sections in order: a fix near the top often deletes the code a later section would restyle.

In a refactor, behavior does not change. A change marked *changes behavior* below goes in the report, not in the diff, unless the user asked for it.

## 1. Make impossible states impossible

Four booleans make sixteen combinations, and most are impossible. Replace a cluster of flags with one union, such as `{status: 'idle'} | {status: 'loading'} | {status: 'success', data} | {status: 'error', error}`, or a reducer whose actions each yield a valid state. Reach for a state machine only when transitions carry retries, resets, or races between requests.

## 2. Keep state close

State lives with the components that read it. Lift it only when a second component reads it. Context carries values that change rarely, such as the theme, the locale, or flags: a value that changes often in a context renders every consumer again. View state worth a link (filters, tabs, a selection) belongs in the URL, which *changes behavior*: it adds history entries.

## 3. Derive, do not sync

Do not store what you can compute. A stored total beside its items drifts, and an effect that copies props into state is an extra render, not data flow. Compute during render, and memoize only a derivation you measured as slow.

## 4. Effects are for the outside world

An effect syncs with something outside the component: a socket, a browser API, a widget from another library, a measurement of the DOM, a timer. Props, state, derived values, and user events are not outside. Otherwise:

- a value computed from others is computed in render;
- a reaction to a user event goes in the event handler;
- state that resets when a prop changes takes a `key` on the component, which *changes behavior*: it remounts and drops focus, scroll, and input values;
- a fetch goes to the query cache, and an effect that must fetch ignores a response that arrives after its cleanup;
- an effect that sets state to trigger another effect becomes one handler.

A correct effect has a purpose you can name, a cleanup, and a complete list of dependencies.

## 5. Server data is not UI state

Data from a server is shared and goes stale. It belongs in a query cache with keys, a stale time, and a retry policy, not in a fetch per component or in a global store. Every mutation names the keys it invalidates. Two sibling components that fetch the same data on their own show that the cache is missing. Adding a query cache *changes behavior*.

## 6. An optimistic update has three parts

Before the request: cancel reads in flight, keep a snapshot, apply the new value. On error: restore the snapshot and show the error. When it settles: invalidate, so the server's answer wins. An optimistic update without its rollback, or one that swallows the error it rolls back from, fails review.

## 7. Last checks

- The same fact stored in two places: keep one owner and derive the rest.
- Logging out clears the stores and the query cache. On a shared device, data left behind is a finding, not a detail.

---
Adapted from `references/state-discipline.md` of `omh-frontend-refactor` (rlaope/oh-my-hermes, MIT). The order of the review and the marks for changes of behavior are kept; the text is reworded and shortened. See `../THIRD_PARTY.md`.
