# Visual direction

The brief, the supplied assets and the project's design system come first. The values below fill what they leave open, so that the piece does not fall back to a centered hero over a grid of equal cards. A restrained report and a vivid festival page can both be right.

## Defaults when nothing sets a direction

| | Value |
|---|---|
| Families | One sans for everything. One mono for code, commands and identifiers only |
| Weights | 400 for body, 450 to 500 for headings and labels, 600 rarely |
| Headings, size/line in px | 72/72, 64/64, 56/56, 48/56, 40/48, 32/40, 24/32, 20/26, 16/24 |
| Text | 20/36 and 18/28 for a lede, 16/24 body, 14/20 compact, 13/18 labels |
| Letter spacing, geometric sans | -0.06em from 40 to 96 px, -0.04em at 24 and 32, -0.02em below. Large numerals and type above 96 px: -0.02em to -0.04em, so that digits and word spaces stay open |
| Light | Background `#FFFFFF`, second background `#FAFAFA`, text `#171717`, secondary text `#4D4D4D`, hairline `#EAEAEA` |
| Dark | Background `#000000`, text `#EDEDED`, secondary text `#A1A1A1`, hairline `#2E2E2E` |
| Spacing | 4, 8, 12, 16, 20, 24, 32, 40, 48, 64 px, then 96 and 120 for sections and slides |
| Shape | Radius 6 px for controls, 8 px for surfaces. Hairlines of 1 px |
| Grid | 12 columns, 6 on tablet, 4 on phone. Prose takes 6 or 7 columns, 60 to 68 characters per line |

## Composition

- Name the layout this kind of piece usually gets. Use it only if the material earns it. When two structures fit, compare two that differ in shape, density and where the evidence sits. Two palettes are not two structures.
- Findings of unequal weight do not go into equal cells. Rank them, or give the decisive one more room.
- An empty rectangle left by a short column or a lone third item is a fault. Reflow it.
- A surface has to be earned: selection, interaction, a warning, or a grouping that spacing cannot show. Try spacing, alignment and type before a border. No cards inside cards.
- When the page feels busy, remove or merge content. When it feels loud, lower competing color, scale and borders. Keep one anchor.

## Vertical rhythm

- Inside a group 8 to 16 px, between groups 24 to 32, at a turn between sections 32 to 48. Keep 64 for a true chapter break. Each level is at least 1.5 times the one below it.
- A heading has about twice as much space above as below. A caption, a source or a legend sits closest to what it qualifies.
- The parent sets the gap and its children carry no margins. Never repair one transition with a margin made for it.
- The padding of a region with a border or a fill is at least the largest gap inside it.
- Blocks side by side share their top and their first baseline.

Test it: list the vertical distances from top to bottom. If you cannot name the relationship behind each one, fix the grouping.

## Type and words

- Tabular figures wherever numbers are compared. A number stays with its unit: `65&nbsp;MB`.
- Peers share size and weight, even when one text is longer. Rewrite before you shrink.
- Leave out all-caps labels above headings, section numbers with no real sequence, and pills around ordinary metadata.
- Hang the opening mark of a pull quote: its own inline element, with a negative `margin-inline-start` near `0.4em`. Most browsers ignore `hanging-punctuation`.
- Say what the product does. Not: seamless, effortless, powerful, robust, supercharge, unleash, game-changing, next-generation, world-class. No rhetorical questions and no "It's not X, it's Y".

## What must be real

- Use the supplied logo file. Never type the name in its place, redraw it, recolor it, or set a product name beside it as a lockup.
- Never invent a screen, terminal output, a command, a metric or a date to fill a visual. With nothing supplied, show the real command, a diff, or a diagram of the mechanism.

Squint at the render: the main claim is obvious. Blur the words: the layout still shows what leads and what belongs together. If every block weighs the same, redesign.

---
Written for mstack.
