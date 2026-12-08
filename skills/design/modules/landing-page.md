# A landing page, a launch page

A visitor arrives cold and decides in seconds whether the page is for them. The page makes what the product does unmistakable, proves it, and makes the next action obvious. It stays neutral, typographic, and exact: the energy comes from scale, from proof, and from the product itself, never from adjectives or effects.

Read `reader-and-evidence.md` and `visual-system.md` first. The minimum checks of any new page are in `page-floor.md`. Then read `guides/frontend-design/GUIDE.md` for the direction: the subject, the idea of the hero, the typeface, and the one bold element. The rules here and in `visual-system.md` are the base, and they win where that guide disagrees. When the user asks for a style, a color, or a personality of its own, that guide sets the palette and the typefaces, the sizes below become defaults, and the rules about the first screen, the actions, and the proof still hold.

## The page

- **The opening.** The first screen holds the headline that defines the page, one supporting paragraph, and the main action, all visible without scrolling at 1440 × 900 and at 390 × 844. A hero image never takes the height that the action needs.
- **The headline** says what the product does, or what changes for the visitor, in about eight words or fewer.
- **Proof in the hero or right under it:** the real command, a view of the product, or the strongest number that has a source.
- **The shape of the hero.** On a desktop, two columns: the headline in columns 1 to 7, and the paragraph, the actions, and the proof in columns 8 to 12. Use one centered column only for a short headline with nothing to set beside it. Never leave half of the first screen empty beside a column aligned to the left.
- **Actions.** One main action and at most one secondary action in any view, as pill-shaped buttons: 40 px tall in the hero and 36 px elsewhere. The labels are in sentence case and name the action, such as "Start deploying", "Get a demo", or "Read the docs". Use the labels the brief supplies. Repeat the same pair once, in a closing section. Mark an external link with ↗.
- **Header and footer.** A header of 64 px with the wordmark on the left, at most five links, and the main action on the right. The first link starts outside the clear space of the wordmark, and no product or event name is attached to it. A quiet footer with the symbol. None of the metadata that a document carries in its header.
- **Layout.** Content up to 1400 px wide, with side margins of 24 px, 12 columns, and gutters of 24 px. Section padding of 96 to 120 px on a desktop and 64 px on a phone. Separate sections with space or with one hairline, not with bands of alternating background.
- **Peers.** Present capabilities that are peers as a ruled grid, with cells divided by hairlines and no card around each, or as rows. Give the most important capability more width than the rest. A wider cell uses its width: its text runs across it, or it holds a piece of proof that the others lack. A wide cell with one narrow column of text and the rest empty is a hole in the grid.
- **Proof.** Show each number with its unit, its population, and its period on the line next to it. State each proof point once at full size; the hero may preview one number that a later section explains, not repeats. Keep a required caveat beside its claim at a readable size, not in a block of footnotes. Quote customers exactly, with attribution. Show customer logos only when they were supplied and approved, in monochrome.
- **Allowed here.** A label in sentence case above a section heading, only where it adds information that the heading lacks, and never on every section. A hairline that fades at its ends. The lines of the layout grid drawn as structure behind a hero.
- **Still rejected.** All-caps tracked labels above headings, color gradients, glows, badge pills such as "New", icon tiles, and a card around every feature.
- **The build.** The page follows the visitor's theme and must hold in both. Give every code block `max-width: 100%` and `overflow-x: auto`.

## Sizes

| Element | Desktop | Phone |
|---|---|---|
| Hero headline | 64 px, line height 1, heading weight, tight letter spacing | 40 px |
| Section heading | 48 to 56 px | 32 px |
| Hero paragraph | 18 to 20 px, in the secondary text color | The same |
| Body | 16 px | 16 px |
| A lone proof number | 64 to 110 px | Scaled to the width |

## Check

- At 1440 × 900 and at 390 × 844, are the headline, the paragraph, the main action, and one proof on the first screen?
- Does the headline say what the product does, in about eight words?
- Is there one main action per view, and does the closing section repeat the same pair?
- Does every number carry its unit, population, and period, and appear once at full size?
- Is every claim, quote, logo, and screenshot real and supplied?
- Does the page read as a memo, with long paragraphs and no action? Then it is the wrong piece.
- Do both themes hold, and does a code block scroll inside its own box at 390 px?

Tell the user what you checked and what you could not. Do not save the review to a file unless asked.

---
Written for mstack. The ideas come from Vercel's public `design.md`, version 2.3.0 (https://vercel.com/design.md). No text is copied, and nothing here speaks for that brand.
