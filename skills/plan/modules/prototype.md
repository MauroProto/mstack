# Throwaway prototype

A prototype is code you will delete, written to answer one question. The question decides its shape.

## Pick the question

- **"Does this logic or state model feel right?"** Build one self-contained HTML file. Put the logic in one `<script>` block as a small pure module (a reducer, a state machine, or a few pure functions) that could be lifted into the real code later. Around it, add buttons for each action and a panel that shows the full state after every action. Add guided walkthroughs for the cases that are hard to reason about on paper. A person who does not code should be able to drive it.
- **"What should this look like?"** Render three or more clearly different variants on the route where the thing will live, switched by a `?variant=` search param and a small floating bar. Keep the real header, data, and density around them: a variant on an empty page always looks fine. Use a new route only when no existing page could host it.

If the request does not say which question it is, and the user cannot be asked, choose by the surrounding code (a backend module means logic, a page or a component means look) and state the assumption at the top of the prototype.

## Rules

1. Write the question at the top, where the user sees it.
2. Mark it as throwaway in its name and place it next to the code it is for.
3. One command or one double-click starts it.
4. State lives in memory. When the question is about a database, use a scratch one with a name that says "prototype".
5. No tests, no error handling beyond what makes it run, no abstractions.
6. Show the state after every action or variant switch.

## Close

Report three things: the question, what you observed when you ran it, and the verdict. Fold a validated decision into the real code only when the user asks. Leave the prototype uncommitted and say where it is; the user decides whether to keep it, commit it, or delete it.

---
Adapted from `prototype` (mattpocock/skills, MIT). The step that commits the prototype to a branch is replaced by the closing report. See `../THIRD_PARTY.md`.
