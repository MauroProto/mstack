# A report, a proposal, a benchmark, a calculator page

A document that someone reads alone, at a desk, and may check line by line. Read `reader-and-evidence.md` first. Charts and tables follow `data-charts.md`. A report uses the same type scale and spacing as an interface: the project's system or, with none, `guides/better-typography/GUIDE.md` and `guides/better-layout/GUIDE.md`.

## The document

- **It opens on the answer.** The title says what happened, what changes, or what has to be decided: "Checkout latency fell 38% after the cache change", not "Performance report". The answer and the evidence that decides it are on the first screen. No hero, and no masthead followed by setup.
- **Two reading speeds.** The title, headings, decisive numbers, and captions carry the argument alone. The tables, the method, and the sources let a reader check it.
- **The measure.** Prose runs 60 to 68 characters per line. Evidence may use the full width: tables, charts, comparisons, the calculator. On a grid of 12 columns, prose takes 6 or 7. Do not leave a table in a narrow column while the rest of the row is empty.
- **It follows the reader's theme,** light or dark, with no visible switch. Both must hold.
- **It is not a campaign.** No persuasion beyond the evidence and no invented call to action.
- **A header and a footer that stay quiet.** The header has the author's real name or mark on the left and, on the right, at most two facts that the source supplies: the customer, the period, the purpose, or the confidentiality. Sentence case. No invented metadata. The footer has one line: who owns the document, or its confidentiality. Separate both from the body with space, not rules. Do not repeat the header's facts as a preamble under it.
- **Sections follow the reader's questions.** Each one answers a new question. The method and its limits come before the sources. The last section is the decision, the next step, or the open question.
- **The method is the one that was used.** Say what was measured, on what, when, and the limit that changes how to read the result.
- **Every number has its context beside it:** the unit, the period, the population or the basis.

## A calculator or a planning tool

A calculator makes one model visible and lets the reader change the assumptions that move the result.

- **One state.** Define the variables, the fixed inputs, the formulas, the units, the ranges, the steps, and the defaults. Keep the state at full precision, compute from it, and round only for display.
- **One control for each variable.** A fixed parameter is not a control.
- **The default result is rendered before any interaction,** and every output that depends on a change updates together.
- **The tool is the main object of the first screen** when using it is the reader's main job. Do not put a static version of the same answer above it, or a recap of the default scenario below it.
- **Native controls** with visible labels and units, visible focus, and one short live status line. Everything works by keyboard and with a screen reader.
- **An invalid entry stays on screen,** next to the last valid result. Do not clamp it or reset it without saying so.
- **Explain a formula, an assumption, or a bound** only where it helps the reader trust or use the model.

The state of the tool follows `ui-state.md`, and its fields follow `forms.md`.

## Check

- Read only the title, the headings, the large numbers, and the captions. Is the argument whole? Could the least specialized reader repeat it?
- At 1440 × 900 and at 390 px wide, are the answer and its deciding evidence on the first screen?
- Does every number carry its unit, period, and basis?
- Did every qualifier of the source survive?
- Do tables own the full width? At 390 px, does a wide table scroll inside its own box instead of being cut?
- Do both themes hold?
- Is the last section a decision, a next step, or an open question?
- In a calculator: does it show a result before any input, and does an invalid entry stay visible?

Tell the user what you checked and what you could not. Do not save the review to a file unless asked.

---
Written for mstack. The ideas come from Vercel's public `design.md`, version 2.3.0 (https://vercel.com/design.md). No text is copied, and nothing here speaks for that brand.
