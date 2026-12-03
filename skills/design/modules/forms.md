# Forms, text input, and dialogs

For writing a form, a text composer such as a chat box or a comment field, or a dialog. The accessibility guide checks the same ground after the code exists; these rules put it in the first draft.

## Labels

- Every control has a visible label tied to it in markup (`<label for>`, a wrapping label, or `aria-labelledby`). A placeholder is an example value, not the label: it disappears on the first keystroke.
- Help text and the error message are linked with `aria-describedby`. A format hint sits above the field, where the browser's autofill list cannot cover it.
- A required field says so in text. No state is carried by color alone.
- A field for personal data declares its purpose in `autocomplete` (`email`, `name`, `tel`, `street-address`, `one-time-code`, `current-password`, `new-password`) with the matching `type` or `inputmode`, so the right keyboard and the password manager appear.

## Errors

- Validate when the user leaves the field or submits, not on each keystroke: three digits of a five-digit postcode are unfinished, not wrong. CSS `:user-invalid` has this timing built in; in JavaScript, keep a touched flag per field.
- Once a field shows an error, check it again on every input, so the error clears as soon as the value is valid.
- Set `aria-invalid` when the visible error appears, not before.
- The error names the problem and the next step.

## Server errors

- The server's answer is the authority. Map each field path in its error response onto that field. An error with no field, or with a path that matches none, goes to one summary for the form.
- After a failed submit, announce once. Move focus to the first invalid field and put a short count ("2 fields need attention") in a live region that was already on the page, or, when no field is at fault, move focus to the summary. Focusing an element and announcing the same text reads it twice.
- A failed submit keeps everything the user typed.
- A conflict (the record changed since it was loaded) is its own state: say that someone else changed it, keep the user's edit, and offer to reload or overwrite. Never overwrite without asking.

## One submit at a time

- The guard lives in the form's `submit` handler, not on the button's click: Enter in a field submits without going through the button. While a submit is pending, the handler returns early.
- The button shows the pending state ("Saving…") and stays focusable (`aria-disabled`, not `disabled`), so focus does not fall to the page.
- When the endpoint is not idempotent, send an idempotency key made once per user intent and reused on retry, so a retry after a timeout does not create the record twice.

## Enter to send, and input methods

Korean, Japanese, and Chinese are typed through an input method, and Enter confirms the word being composed. A handler that sends on every Enter sends half-written text.

- A single-line input inside a `<form>` needs no handler: the browser already waits for composition.
- A multiline field with its own Enter-to-send checks composition first: when `event.isComposing || event.keyCode === 229` (read from the native event in a framework that wraps events), the Enter belongs to the input method, so return without sending. Run this check before any Enter branch, with or without modifiers.
- Shift+Enter inserts a newline, and a visible send button always remains.
- Check it by typing Korean or Japanese with a real input method and pressing Enter to confirm a word: nothing is sent until the next Enter.

## Dialogs

- Prefer the platform `<dialog>` opened with `showModal()`, and the `popover` attribute for a non-modal overlay, over a focus trap built by hand.
- On open, focus moves to the first field, or to the heading when there is none. Escape closes it, and focus returns to the control that opened it.
- A dialog that holds unsaved input asks before discarding it on an accidental close, and Escape runs the same check as the close button.
- A destructive confirmation names the action on its button ("Delete project"), never "OK".

## Browser support

`:user-invalid`, `popover`, `closedby`, and the newest dialog behaviors reached browsers at different times. Check each against the project's support target. A feature newer than the target ships with feature detection and a fallback. One that cannot be detected ships only as an enhancement whose absence the page tolerates.

---
Adapted from `references/forms-and-input.md` of `omh-frontend` (rlaope/oh-my-hermes, MIT), reworded and shortened. The browser versions for scroll locking behind a modal are not included. See `../THIRD_PARTY.md`.
