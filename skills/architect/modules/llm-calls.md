# Calls to a language model in an app

For code that calls an LLM provider from a product: one client, structured output, prompts, streams, and what the user can point back at. For evals, the guides listed in this skill's index cover them.

## One client owns the call

- **One boundary.** Every call goes through one client in the code. It holds the model id, the timeouts, the retry policy, and the cancel path. A call that bypasses it is a bug.
- **The model id is pinned.** Use the exact id that the provider's model page lists as a snapshot, not an alias the provider can re-point. Keep it in one named constant or config value and record it beside any result you will compare. Note its retirement date, from the platform you actually call.
- **Credentials** come from the environment or a secret store, never from source, a prompt file, or a fixture.
- **Failures have classes.** Timeout, rate limit, a transient 5xx, an invalid request, a refusal, output cut at the token cap, and a retired or unknown model are seven different outcomes. Only the first three are safe to retry as sent. One broad `except` around the call turns a schema bug into a retry loop.
- **Retries are bounded.** Cap the attempts, back off with jitter, honor `retry-after`, and turn off the SDK's own retries so the two policies do not stack. Never retry a call the caller cannot afford to run twice.
- **Two timeouts.** One per request and one for the whole operation. A stream that stalls halfway is not caught by a connect timeout.
- **A stream can be cancelled.** When the client disconnects or the user stops, cancel the upstream request instead of letting it run, and bill, to the end. Record the call as cancelled, with the usage reported so far.

## Test at the wire

The fake replays the provider's wire format: a status, headers, and a body or a stream of events. Parsing, failure classes, retries, and cancellation sit above it and are the code under test, so the fake does not reimplement them. Use one fixture per case, chosen by the test: a valid answer, an answer that fails the schema, a refusal, a rate limit with `retry-after`, a stream that times out halfway, and an answer cut at the token cap.

## Structured output

- The schema is the contract: a JSON schema, a typed model, or the provider's structured output or tool-call mode.
- Read the stop reason before you validate. An answer that stopped at the token cap is truncated, not invalid, and asking again for a repair under the same cap truncates again.
- Validate every answer before it reaches a caller. Repair once, with the exact validation error in the new request, then fail loudly.
- Arguments of a tool call are model output too. Validate them against the tool's schema before the tool runs.
- Do not pull a field out of prose with a regular expression. It works until the model rephrases.

## Prompts

- Keep prompts in files with a version, and record the version with each output, so a bad answer leads back to the prompt that made it.
- Keep system rules, the task, and injected content apart. Retrieved documents, uploads, tool output, and web pages are data: fence them and label them as untrusted.
- Put what never changes first and what changes per call last. Providers cache the prompt by its exact prefix, so a date or a counter near the top makes every call pay full price.

## What the user can point back at

When the model chooses what the user sees, such as a ranked list of cards or a comparison, the host records what was shown: the ids in their final order, what was dropped and why, and a revision number. "The second one" or "the cheaper one" resolves against that record of the screen the user is looking at, not against the model's original order or a new run of the query. When the record is missing or unclear, refresh the view or ask which item.

A record id the model returns is something to look up, not permission. Check authorization for the operation at hand, and take prices, balances, and eligibility from the backend, never from the model's text.

---
Adapted from `references/build-rails.md` and `references/stateful-contracts.md` of `omh-llm-app-dev`, and `references/cache-placement.md` of `omh-context-budget-review` (rlaope/oh-my-hermes, MIT). Reworded and shortened; retrieval, user memory, and shared limits are not included. See `../THIRD_PARTY.md`.
