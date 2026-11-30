# Interview

For stress-testing a plan, a decision, or an idea until you and the user mean the same thing.

Treat the plan as a tree of decisions: each decision opens the ones that depend on it. Work in rounds.

1. **Find the frontier.** These are the decisions whose prerequisites are settled, the ones you can ask now without guessing an earlier answer. A question that depends on another question in the same round belongs to a later round.
2. **Look up the facts first.** If a question needs a fact from the code, the config, or the docs, find it yourself before the round. Do not ask the user for anything you can read.
3. **Ask the whole frontier in one message.** Number the questions. For each one, give two or three options with what follows from each, and say which you recommend. A yes-or-no question hides the alternatives, so do not ask one when options exist.
4. **Wait for the answers.** Then recompute the frontier and ask the next round.

When the user says "it should" or "users want", ask for the last real case: who, when, and what happened. A rule with no case behind it is a guess. Mark it as one.

Close with three lists and ask the user to confirm them:

- what was decided;
- what is out of scope, which is never empty: write down what you agreed not to do;
- what is still assumed, and who can settle it.

Do not act on the plan until the user confirms.

---
Adapted from `grilling` (mattpocock/skills, MIT). The options with consequences, the last real case, and the out-of-scope list are added; the sub-agent is removed. See `../THIRD_PARTY.md`.
