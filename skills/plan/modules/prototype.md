# Settle a product choice

Use an established pattern for a cheap, reversible choice. For a costly one, write the question first, with the observation that would rule out the option you favor and the time you will spend. A prototype is code you will delete.

- **Does this logic feel right?** One self-contained HTML file. The logic is a small pure module, a reducer or a state machine, that could move into the real code. Around it, a button per action and a panel with the full state after each one. Add walkthroughs for the hard cases.
- **What should it look like?** Three or more variants on the real route, switched by `?variant=` and a small floating bar. They differ in structure: layout, order of information or main action. Color, spacing and copy cannot settle a layout question. Keep the real header, data and density around them: a variant on an empty page always looks fine.
- **Which contract?** Write one real caller against each option, and compare what it costs to reverse.

Mark it as throwaway in its name and start it with one command. State lives in memory and writes are faked. No tests and no abstractions.

Report the question, what you observed, the verdict and how far it holds: the data, the tasks and the environment. Inconclusive is a verdict. Move the decision into the product only when asked, and leave the prototype uncommitted.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
