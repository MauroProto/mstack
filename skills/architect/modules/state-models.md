# Modeling a system that moves between states

For a product flow, a protocol, or a service with states, when the question is "can it get into a bad state?" or when a bug is easier to show as a path. On request.

## Write the model

1. **States in the reader's words.** "Paying", "Lease held, write pending". The reader decides whether the behavior is right, so no variable names.
2. **Rules as invariants.** Each rule the reader agrees to is a statement that must hold in every state: "an order is never both refunded and shipped". If the model has no variable for a rule, add the variable. Never weaken a rule to make it hold.
3. **Steps as named actions,** as the user sees them: "you press pay", "the charge fails". Give each one its condition.
4. **End states.** A state with no step out is a deadlock unless you say it is a correct end.

Keep it small: two users, two items, one retry. Most bugs of this kind show up at small sizes.

## Explore it

From the start state, apply every step that is enabled, to every new state, breadth first. Record for each state the step that first reached it. That gives the shortest path to every state.

- By hand or with a short script for a small model.
- With a model checker for a large one. If the user has TLA+ and TLC installed, write the spec with one named action per step and each rule as an `INVARIANT`. Ask before installing a checker.

For each state that breaks a rule, report the shortest path to it, step by step.

## Draw it

A Mermaid `stateDiagram-v2`, in the reader's words, with the breaking states marked.

- About 20 arrows at most. Above that, merge the states that behave the same, and drop a detail the reader does not need.
- Keep every state of a bug path.
- Every state is reachable by arrows from the start. Hide all the steps of an arrow or none.
- Say what the chart hides and what the model leaves out.

## Check it against the code

A model can be wrong. Replay each bug path against the real code, as a test or a live reproduction, one step per action. If the bug does not occur, assume the model is wrong until you show otherwise.

---
Adapted from `statechart` (pstack, MIT): the rules for the spec, the chart, and the hand-off, shortened. Its command, which installs TLC and Java on first run, and its renderer are not included; the exploration by hand is new. See `../THIRD_PARTY.md`.
