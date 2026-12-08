# The look of a piece that argues

The visual system shared by a report, a landing page, a slide deck, and a card. Read `reader-and-evidence.md` first. The module of the piece sets the scale, the frame, and the density, and it wins where it disagrees with this file.

On a new page with the look left open, this file is the base and `guides/frontend-design/GUIDE.md` adds the direction: what the page is about, the idea of its hero, its typeface, and the one bold element. Keep everything around that element inside the rules below. When the user asks for a style, a color, or a personality of its own, that guide sets the palette and the typefaces, and the rules below about the grid, the rhythm, the hierarchy, the evidence, and access still hold.

In a repo with its own design system, use its tokens, components, type, and theme API instead of the values at the end of this file. Do not add a second system next to it. The rules about relationships still apply: alignment, rhythm, restraint, and honest evidence.

All the pieces speak one visual language: one type family, a neutral palette, one grid, the real product and the real evidence as the imagery, and restraint. Between a report, a landing page, a deck, and a card, what changes is the scale, the density, and the pacing. The language does not change. None of them should look like the interface of a product, a generic SaaS template, or a stock slide theme.

## Authorship

- Every piece carries the real mark of whoever signs it, where the eye starts or where it ends, and nowhere else in the same view.
- Use the full wordmark when there is room and the symbol alone when space is tight.
- Choose the dark or the light variant of the mark for the background it sits on, whatever the viewer's theme is.
- Keep clear space around the mark, about the height of its symbol, and never make it larger than the title of the piece.
- The mark stands alone. Never set the name of a product, a team, an event, or a section beside it to build a lockup. Use the official logo of a product when one exists; otherwise name the product in the headline or the body.
- Never type the name in place of a wordmark that exists, draw your own version, recolor it, reshape it, or put it in a badge or a tile.
- Use the logo files the user supplies or the owner publishes. Ask before you fetch them.
- A piece never presents itself as coming from a brand that did not sign it.

Where the mark sits, and what goes with it, is set by the module of the piece.

## Grid and alignment

- Use one outer grid for the header, the title, the sections, the evidence, and the footer: 12 columns on a desktop, 6 on a tablet, 4 on a phone.
- Prose takes 6 or 7 of the 12 columns. Tables, charts, calculators, diagrams, and the main comparisons may take all 12.
- Every object aligns to a shared edge, a baseline, a grid line, or a deliberate optical center.
- Blocks that are equivalent share their type roles, the position of their values, their inner rows, and the alignment of their actions.
- A heading and a paragraph set side by side align on their first baselines.
- A table owns the full evidence width of its section.
- Do not leave content in a narrow track while usable columns stay empty.
- Make the gutters unmistakable. A wrapped heading, label, or line of prose must not seem to continue into the next column. When two columns can be read as one line, widen the gutter, shorten or rebalance the content, or stack the columns.
- Open space must make the main object stronger. A large empty rectangle left by a split that is not full, by a third item alone on its row, or by proof that arrives late is a layout fault. Reflow or rebalance.
- Three true peers normally take one row of three columns. One peer may get more width when its difference means something.
- Do not force findings of unequal weight into equal cells. Rank them, group them, or give the decisive one more visual consequence, so that the geometry matches the argument.

## Type

- Use one sans family for prose, headings, labels, controls, tables, and every number: totals, dates, counts, percentages, durations, and money.
- Use the monospace family only for code, commands, paths, raw tokens, timestamps, and short operational identifiers such as a region, a plan, a SKU, an account, or an environment ID. Set only the identifier in monospace, not its sentence and not the whole table.
- Use the roles of the type scale. Do not create arbitrary sizes or numeric weights.

| Role | Use it for |
|---|---|
| Display | The single statement that defines the page, when the scale is earned |
| Title | The normal title of a page |
| Large heading | A major turn between sections |
| Smaller headings | Nested structure |
| Lede | One short passage that orients the reader |
| Body | Reading |
| Label | Compact names |
| Caption and metadata | Context that is subordinate to a piece of evidence |

- Headings use the weight defined for headings, body text is regular, and emphasis is rare.
- Use tabular figures wherever numbers are compared in a column.
- Peers always share role, size, weight, line height, and number format. Never resize one because its text is longer or its value is larger.
- Keep body text at a comfortable size and line height. Never use tiny grey text to make the density fit.
- Keep prose near 60 to 68 characters per line. Rewrite before you shrink.
- Build the hierarchy with type before surfaces or color.
- Separate paragraphs with space. No indent on the first line.
- Look at the important line breaks. Fix a word stranded in a large heading or a lede by improving the copy or the measure, not by shrinking that one element.
- A number stays on one line with its unit, and a version or a product name stays whole. Join them with a non-breaking space: `65&nbsp;MB`.

## Vertical rhythm

Distance is the first signal of structure: what belongs together sits closer than what does not, in every piece.

1. **One scale.** Every vertical distance is a step of the spacing scale. Never use a value outside the scale to make something fit.
2. **Few levels, clearly apart.** Choose one distance for each relationship and hold it through the piece: inside a unit, such as a label, its value, and its detail; between the items of a group; between groups; between sections. Each level is at least 1.5 times the one below, so that no gap can be read as its neighbor. Most pieces need four distances, and rarely more than six.
3. **A heading belongs to what follows.** The space above a heading is at least twice the space below it. A heading is never closer to the block before it than to its own content.
4. **A note binds to its object.** A caption, a source, a legend, a helper, or a unit sits closer to what it qualifies than to anything else, and the space after it is at least twice the space before it.
5. **Same relationship, same distance.** Every section break is identical. Every heading of one level has the same space above and the same space below. Peers match line for line.
6. **Leading tightens as type grows.** About 1.5 for body text, 1.2 to 1.3 for headings, 1 to 1.1 for display type. Loose leading on large type reads as a stray gap.
7. **Columns share a top.** Blocks set side by side start on the same line, align their first baselines, and use the same gap between rows.
8. **A container holds its content.** The padding inside a region with a border or a fill is at least as large as the largest gap inside it, and its first and last children add no outer margin.

Test it: list the vertical distances from top to bottom. If you cannot name the relationship behind each one, or two different relationships share one distance, fix the grouping.

- **Every gap has one owner.** A flow, a stack, a grid, or a wrapper sets the gap, and its children add no margins of their own. In your CSS, reset the margins of the direct children of a group and use the spacing scale.
- **Usual ranges.** Inside a group, 8 to 16 px. Between groups, 24 to 32 px. At a major turn between sections, 32 to 48 px. Keep 64 px for a true chapter break between two substantial sections, never as the default gap of the page. These express relationships. They are not one rule for every stack.
- **Judge the whole transition, not only its value.** A large gap next to a split that is not full, a short section, or a sparse last row adds to the emptiness even when the value is on the scale. Reduce the gap, rebalance the grid, or stack the content until the open space has a purpose.
- **Group before you space.** Do not leave a heading, an explanation, and a list as unrelated siblings inside a grid cell. Group them, align the equivalent roles across peers, and let the group own its inner rhythm.
- **No single-use margin.** Do not repair one awkward transition with a margin made for it. Repair the grouping or the owner of the gap.

## Words

- Headings are in sentence case and state the specific claim or the reader's question. A useful title says what happened, what changes, or what decision is needed. It does not name the genre.
- Avoid all-caps labels above a heading, overlines, decorative section numbers, forced symmetry, a repeated cadence, generic praise, and the vocabulary you used to build the piece.
- Prefer concrete nouns and active verbs. Avoid em dashes.
- Write like a trusted colleague: clear, competent, and direct.
- Use numerals, a thousands separator from four digits, the serial comma, curly quotes, and the exact capitalization of product names.
- Name every action with a verb and its object.
- Do not write seamless, effortless, powerful, robust, blazing, supercharge, unleash, revolutionize, game-changing, cutting-edge, next-generation, world-class, or best-in-class. Say what the product literally does, with a specific verb and noun.
- No rhetorical questions, no exclamation marks, no "It's not X, it's Y", and no "No X. No Y. Just Z."
- **Hang the opening quotation mark** of a pull quote, a testimonial, or a quote slide outside the edge of the text, so that the first letter, not the mark, lines up with the later lines and with the attribution. Put the opening mark in its own inline element and pull it out by its own width with a negative `margin-inline-start`. Start near `0.4em` and confirm against the rendered typeface. Do not rely on `hanging-punctuation`: most browsers ignore it. In a slide, an image, or a frame of a design tool, place the mark just outside the edge of the text box, still inside the outer margin. Only the opening mark hangs; the closing mark stays attached to the last word.

## Color, surfaces, and boundaries

- Design in monochrome. Use color only when it adds real meaning to a state, an action, or data, and pair it with a cue that is not color.
- Do not turn a recommendation, a saving, a cost, or the longest bar green because it is favorable or important.
- In a chart, use color only to tell series apart or to encode a state that has a source.
- A page follows the light or dark theme of its viewer, with no visible switch. A deck or a card cannot follow its viewer: choose one theme for the whole piece from where it will be seen, and hold it.
- The page is normally one continuous background. A surface or a boundary has to be earned: it communicates selection, interaction, a warning, contrast, or a real grouping that spacing cannot express.
- Try spacing, alignment, type, and a change of density before a border or a box.
- Do not wrap every section, metric, or comparison in a card. No panels inside panels.
- Keep the corner radii small and the same everywhere.
- Build a strong contrast band as one component that owns the colors of its nested text, borders, and controls in both themes. Do not improvise one section by section.
- Diagnose quantity apart from intensity. When the page feels busy, remove, combine, or reorder content. When it feels loud, reduce the competing color, scale, weight, borders, surfaces, and motion. Keep one deliberate anchor: restraint must not flatten the page into neutral sameness.
- Reject decorative gradients, gradient text, glows, blobs, stripes, textures, grid backgrounds, glass effects, imitations of paper, colored side rails, ornamental shadows, and fake depth. A gradient is acceptable only as a labeled continuous data scale.

## Motion

- Still by default. Never add a marquee that scrolls by itself, a simulated typing cursor, or a status dot that pulses for decoration.
- Add motion only when it explains a change of state, keeps continuity, or confirms an action.
- Never make reading wait for an animation, reveal every section on scroll, move imagery on hover, or add bounce, parallax, cinematic transitions, sound, or spectacle.
- The piece is complete with motion off, and it respects the reduced-motion preference.
- Delight comes from evidence that is unusually clear or from interaction with unusually little friction: a comparison understood at once, a calculator that makes a model obvious, an interaction made for this reader that removes work. Do not manufacture personality with jokes, celebration, hidden surprises, decorative motion, or effects.

## Media and icons

- Use a supplied screenshot, diagram, customer image, or logo only when it is evidence or it clearly improves understanding.
- Never add stock imagery, decorative generated illustrations, abstract shapes, fake product screenshots, or a hero image because a hero is expected to have one.
- Do not use icons as decoration, and do not put them in colored tiles. Prefer a text label, unless an established icon makes an action faster to recognize.
- When a piece needs a visual and none was supplied, show the product itself from the supplied facts: the real command in a code block, a diff, or a diagram of the mechanism drawn as crisp vector shapes.
- Never invent an interface state, terminal output, a metric, a command, a flag, a date, or a label to fill a visual.

## Access and narrow screens

- Use landmarks, one descriptive `h1`, headings in order, a skip link, native controls, semantic tables, figures with captions, accessible names, visible focus, and text alternatives.
- Meet WCAG AA, and never rely on color alone. The source order is the reading order.
- Do not hide the overflow of the page. Give the children of a grid or a flex container `min-width: 0`, and reflow before you shrink.
- Keep type and controls at readable sizes on a narrow screen.
- A short comparison may stack. A long ledger may scroll inside its own box when reordering and simplifying cannot keep the lookup.
- On a narrow screen, a table, a code block, or a command scrolls inside its own container with its content whole. The page or a parent never clips it.
- Only the table or the code scrolls. Its caption, its notes, and its heading stay outside the box that scrolls. Evidence the reader needs at a glance, such as the values of a row of bars, reflows so that it is on screen without scrolling sideways.
- A slide or a card keeps real text in reading order, enough contrast for its fixed theme, and a text alternative for every chart.

## Default values

Use these when the project has no system of its own, and for the sizes that the module of a piece names. They form one system: do not mix them with another palette or scale.

- **Families.** One sans family for everything except code and identifiers, and one monospace family for those, with the system fonts as the fallback.
- **Weights.** 400 for body text. A slightly heavier weight for headings: 450 where the family has it, 500 otherwise. 500 for labels and emphasis. 600 rarely.
- **Heading scale,** size over line height in px: 72/72, 64/64, 56/56, 48/56, 40/48, 32/40, 24/32, 20/26, 16/24.
- **Text scale:** 20/36 and 18/28 for hero and lede text, 16/24 for body, 14/20 for compact text, 13/18 for labels and metadata.
- **Letter spacing** tightens as the type grows. In a geometric sans, about -0.06em from 40 to 96 px, -0.04em at 32 and 24 px, and -0.02em below. Above 96 px, and for large numerals at any size, use -0.02em to -0.04em so that the spaces between words and the digits stay open. Check the result against the typeface.
- **Light theme.** Background `#FFFFFF`, secondary background `#FAFAFA`, main text `#171717`, secondary text `#4D4D4D`, hairline `#EAEAEA`.
- **Dark theme.** Background `#000000`, main text `#EDEDED`, secondary text `#A1A1A1`, hairline `#2E2E2E`.
- **Contrast surface.** `#171717`, with text `#EDEDED` and secondary text `#A4A4A4`.
- **Spacing.** A base of 4 px: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, then 96 and 120 for the margins of sections and slides.
- **Shape.** A radius of 6 px for controls and 8 px for surfaces. A pill radius only for the actions of a landing page. Hairlines are 1 px.

When the output is not HTML and CSS, such as a presentation file, a frame in a design tool, or a generated image, build from these values and follow every other rule unchanged.

---
Written for mstack. The ideas come from Vercel's public `design.md`, version 2.3.0 (https://vercel.com/design.md). No text is copied, and nothing here speaks for that brand.
