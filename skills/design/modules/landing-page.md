# A landing page, a launch page

A visitor should be able to tell what the product does, why to believe it and what to do next. Match the tone and visual direction to the audience and the brief.

Read `reader-and-evidence.md` and `visual-system.md` first. Use `guides/frontend-design/GUIDE.md` for choices the brief leaves open. Check `page-floor.md` before delivery. The layout and sizes below are starting points. Preserve the product's identity and the user's copy.

## The page

- **The opening.** The first screen holds the headline that defines the page, one supporting paragraph, and the main action, all visible without scrolling at 1440 × 900 and at 390 × 844. A hero image never takes the height that the action needs.
- **The headline** says what the product does or what changes for the visitor. Aim for a short phrase. Keep the words the meaning and language require.
- **Proof in the hero or right under it:** the real command, a view of the product, or the strongest number that has a source.
- **The shape of the hero.** A short message can stand alone. Try a 7/5 split when a demo or proof benefits from sharing the opening. Choose the composition that makes the message and action easiest to find at both widths.
- **Actions.** Give the main action clear priority and an accessible label. Use the project's button shapes and target sizes. Repeat the action when it helps people finish a longer page.
- **Header and footer.** Reuse existing navigation and respect the wordmark's clear space. A compact 64 px header is one option. Let text, zoom and touch targets determine the height.
- **Layout.** One starting grid uses a 1400 px maximum, 12 columns and 24 px gutters. Adjust spacing to the content, brand and viewport.
- **Peers.** Choose rows, a grid or cards that make related capabilities easy to compare. A wider cell should use its width for text or evidence. Rebalance a row that leaves an accidental hole beside a narrow block.
- **Proof.** Show each number with its unit, its population, and its period on the line next to it. State each proof point once at full size; the hero may preview one number that a later section explains, not repeats. Keep a required caveat beside its claim at a readable size, not in a block of footnotes. Quote customers exactly, with attribution. Show customer logos only when they were supplied and approved, in monochrome.
- **Style.** Use labels, gradients, illustrations or effects when they serve the concept. Keep the action and proof legible across the whole background.
- **The build.** Follow the project's theme behavior. Give every code block `max-width: 100%` and `overflow-x: auto`.

## Example sizes

| Element | Desktop | Phone |
|---|---|---|
| Hero headline | 64 px, line height 1, heading weight, tight letter spacing | 40 px |
| Section heading | 48 to 56 px | 32 px |
| Hero paragraph | 18 to 20 px, in the secondary text color | The same |
| Body | 16 px | 16 px |
| A lone proof number | 64 to 110 px | Scaled to the width |

## Check

- At 1440 × 900 and at 390 × 844, are the headline, the paragraph, the main action, and one proof on the first screen?
- Can a first-time visitor explain what the product does?
- Is the intended next action easy to find and operate?
- Does every number carry its unit, population, and period, and appear once at full size?
- Is every claim, quote, logo, and screenshot real and supplied?
- Does the page read as a memo, with long paragraphs and no action? Then it is the wrong piece.
- Does each supported theme hold, and does a code block scroll inside its own box at 390 px?

Tell the user what you checked and what you could not. Do not save the review to a file unless asked.

---
Written for mstack. The ideas come from Vercel's public `design.md`, version 2.3.0 (https://vercel.com/design.md). No text is copied, and nothing here speaks for that brand.
