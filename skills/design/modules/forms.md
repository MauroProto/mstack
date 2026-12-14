# Forms and dialogs

**Inputs.** Give every control a persistent, visible label. Link help and errors with `aria-describedby`. Show errors after interaction, set `aria-invalid` with the message and clear it as soon as the value is valid.

**Submit.** Guard in the form submit handler so Enter and clicks share one pending state. Keep focus and convey busy status. Reuse a stable key for retries when the API supports idempotency. Preserve the API contract.

Check both network failures and HTTP status. Preserve input on failure. Map server errors to fields and unmatched issues to an accessible summary. Announce once, focus the first invalid field or summary, and allow a retry. Explain conflicts before overwriting anything.

**Composers.** Prefer native single-line behavior. For multiline Enter-to-send, return on `event.isComposing || event.keyCode === 229` before handling modifiers. Some keyboards report 229 even when the composition flag is false. Let the user finish that word without sending it. Support Shift+Enter and a visible submit button. Verify with an actual input method when available.

**Dialogs.** Use native semantics where supported. Set initial focus, respect Escape, protect unsaved edits and restore focus on close. Name destructive actions explicitly.

Test keyboard and pointer submission, repeated actions, failure recovery and narrow screens. Check browser support against project targets.

---
Adapted from omh-frontend forms and input (rlaope/oh-my-hermes, MIT). Shortened for mstack 0.5.0. See `../THIRD_PARTY.md`.
