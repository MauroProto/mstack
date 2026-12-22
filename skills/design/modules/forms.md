# Forms and dialogs

## Fields

- A visible label tied in markup. A placeholder is an example, not the label. Help and errors are linked with `aria-describedby`. A format hint sits above the field, where the autofill list cannot cover it.
- Personal data declares `autocomplete` (`email`, `tel`, `street-address`, `one-time-code`, `current-password`, `new-password`) with the matching `type` or `inputmode`.
- Validate on blur or submit, not on each keystroke: three digits of a five-digit postcode are unfinished, not wrong. CSS `:user-invalid` has this timing. Once an error shows, check on every input so that it clears at once. Set `aria-invalid` when the error appears, not before.

## Submit

- Guard in the form's `submit` handler, not on the button's click: Enter submits without the button. While pending, return early.
- The pending button uses `aria-disabled`, not `disabled`, so that focus does not fall to the page.
- When the endpoint is not idempotent, send a key made once per user intent and reuse it on retry.
- Check both network failures and the HTTP status. A failed submit keeps everything the user typed.
- Map each server error to its field. One with no matching field goes to a summary for the form.
- Announce once. Either focus the first invalid field and put a short count in a live region that was already on the page, or focus the summary. Focusing an element and announcing the same text reads it twice.
- A conflict is its own state: someone else changed the record. Keep the user's edit and offer to reload or overwrite.

## Enter to send

Korean, Japanese and Chinese are typed through an input method, and Enter confirms the word being composed. In a multiline field, return on `event.isComposing || event.keyCode === 229` before any Enter branch, reading the native event. Some keyboards report 229 when the composition flag is false. A single-line input in a `<form>` needs no handler. Shift+Enter inserts a newline and a visible send button remains.

## Dialogs

- `<dialog>` with `showModal()`, or `popover` for a non-modal overlay, before a focus trap built by hand.
- Focus moves to the first field and returns to the control that opened it. Escape runs the same unsaved-edits check as the close button.
- A destructive confirmation names its action, "Delete project", never "OK".

Check `:user-invalid`, `popover` and `closedby` against the browsers the project supports. Test by keyboard, with a double submit, a failed request and a narrow screen.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
