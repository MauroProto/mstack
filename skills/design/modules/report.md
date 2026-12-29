# Report, proposal or calculator

Read alone, at a desk, by someone who may check it line by line. Use `reader-and-evidence.md` for the argument, `data-charts.md` for data and `visual-system.md` where the project sets no style.

- **Open on the answer.** "Checkout latency fell 38% after the cache change", not "Performance report". The answer and its deciding evidence are on the first screen at 1440 × 900 and at 390 px wide. No hero, no executive summary that a conclusion repeats.
- **Quiet frame.** The header has the author's real name or mark and at most two supplied facts, such as the customer and the period. The footer has one line. No invented metadata, and no preamble that repeats the header.
- **Sections follow the reader's questions.** The method and its limits come before the sources. The last section is the decision, the next step or the open question.
- **Method.** What was measured, on what, when, and the limit that changes how to read the result.
- **Width.** Prose keeps its measure of 60 to 68 characters. Tables and charts use the full width of the section.

## A calculator

- Define the variables, fixed inputs, formulas, units, ranges, steps and defaults in one state. Keep it at full precision and round only for display.
- One control per variable. A fixed parameter is not a control.
- Show the default result before any interaction. Every output that depends on a change updates together.
- The tool is the main object of the first screen. Do not put a static copy of the same answer above it.
- An invalid entry stays on screen beside the last valid result, marked as such. Never clamp or reset it silently.
- Check one worked example by hand, and test zero, empty and extreme values. Fields follow `../guides/better-accessibility/forms.md`, state follows `ui-state.md`.

---
Written for mstack.
