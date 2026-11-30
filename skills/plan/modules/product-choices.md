# Product and scope choices

For a tradeoff between what is easier to build and what is better to use, a question of what to include, and a design decision with no precedent in the repo.

## Name the user

The user is whoever consumes the work. For a screen it is the end user. For a library or an internal API it is the developer who calls it. For the code itself it is whoever maintains it next. Describe each option by what that person sees and does, not by what it costs to build.

## Fewer and finished

- Every feature, control, and option needs a reason that comes from the central task. One you cannot tie to it stays out; say that you left it out.
- Three finished features beat ten rough ones. Finished means the empty, loading, and error states exist, every action gives feedback, and the details (alignment, spacing, transitions) were looked at.
- When the convenient implementation makes the experience worse, say so with the cost of each side, and recommend the better experience. Do not pick the convenient one in silence.
- Scope belongs to the user. Propose a cut or an addition; do not make either without saying it.

## No precedent: compare before you commit

When the repo has no pattern for the decision and it is costly to reverse, put two or three options side by side before choosing. They must differ in the idea, not in a parameter.

- When the answer depends on how it feels, build the options as throwaway variants on the same data (see `prototype.md`) and compare them running.
- When it is logic or structure, write each option as a signature, one example of a caller, and what it would cost to undo.

Recommend one, and say which observation decided it. When the repo already has a pattern, or the choice is cheap to reverse, skip the comparison: choose, and state what you assumed.

---
Adapted from `principle-experience-first` and `principle-exhaust-the-design-space` (pstack, MIT). See `../THIRD_PARTY.md`.
