# A piece that argues: the reader, the answer, the evidence

For anything made to inform or persuade someone outside the product: a report, a proposal, a benchmark, a comparison, a calculator page, a landing page, a slide deck, a social card. Read this first, then the module of the piece. For a screen of a product, use the `better-*` guides instead.

## Five questions before any design

1. Who will see it, and what do they have to understand, decide, or do?
2. Where will they see it: alone at a desk, in a room behind a speaker, or small in a feed?
3. What is the strongest answer the material supports?
4. Which evidence earns that answer?
5. Which limit, tradeoff, or unknown would change how the answer is read?

Read all the material before you design. Sort it into what was observed, what was derived, what is a projection, and what is a recommendation. Keep the facts, units, dates, formulas, sources, and qualifiers exactly as supplied. Never invent an owner, a deadline, an approval, a level of certainty, or a number. When something is unknown, leave it out or label it as unknown.

Ask the user only when a guess could change the meaning: money, a legal or security claim, privacy, a formula, a unit, who the customer is, the recommendation, or the call to action. Ask those in one batch. For the rest, go on and say what you assumed.

## Choose the piece

| Piece | How it is seen | What leads | Then read |
|---|---|---|---|
| Report, proposal, brief, benchmark, comparison | Alone, at a desk, to decide from evidence and sometimes to check it | The answer and the evidence that decides it | `report.md` |
| Calculator or planning page | Alone, to test assumptions | The working tool | `report.md` |
| Landing page or launch page | A visitor arrives cold and decides in seconds | What the product does, the main action, one proof | `page-floor.md` |
| Slide deck | A room follows a speaker; each slide is seen for seconds, from far away | One point per slide | `slide-deck.md` |
| Social card, link preview, title card | Small, in a feed, next to competing content | One statement | `social-card.md` |

The piece sets the scale, the density, and the frame around the content. A mixed piece takes its rules from its container and borrows the evidence rules for the part inside: a launch page that holds a calculator is still a landing page, and a table in the appendix of a deck still follows the table rules in `data-charts.md`.

Do not carry the habits of one piece into another. A deck is not a report cut into frames. A landing page is not a memo. A report is not a campaign.

## Two reading speeds

A document is read at two speeds. Build both.

- **The fast read** is the title, the headings, the decisive numbers, the captions, and the conclusion. Read alone, they carry the whole argument. Write them in plain words that the least specialized reader named in the brief could repeat.
- **The check** is the exact tables, the assumptions, the method, the caveats, and the sources. Exact metric names and technical terms live here.

Then:

- Define an unfamiliar term in plain words where it first appears, and keep using the exact term after that.
- Simplify the words, never the claim. Keep every qualifier that changes the meaning: the population, the period, the unit, the condition, the basis of the comparison. A result measured in one region is not a result "everywhere". "No significant difference" is not "the same".
- Prefer a concrete statement to a word of judgment. "Loads in 1.2 s on a mid-range phone" says more than "fast".
- Describe the method that was used and the limits that change how to read it. Leave out the diary of failed attempts, unless a change of method affects how far the result can be trusted.
- Order the content by what the reader needs, not by the order of the source.
- Every section answers a new question from the reader. Merge the duplicates. Each claim has one home: a later table may hold the exact values, but a second summary, chart, or conclusion must not repeat the same answer at the same size.
- A long ledger goes after the decision, or behind a native disclosure. A table with dozens of rows and a filter opens on a neutral subset that matters to the decision, such as all the failures or every row the text names, not on "All". Say which filter is active and what its rule is. Never choose the favorable rows by hand. Show how many rows are visible and how many exist, with a way to see them all.
- Keep your working vocabulary out of the copy. Words such as "hierarchy" or "composition" describe how you built the piece, not what the reader came for.

## The opening is the argument

- The first screen of a page, the first slide of a deck, or the whole of a card states the argument. It is not a masthead followed by setup. Someone who sees only that part should remember the main relationship, the decision, or the tool, and not only a title or a mood.
- Name to yourself the layout that this kind of piece usually gets. Use it only when the material earns it.
- When the material allows more than one structure, compare two that really differ in shape, density, and where the evidence sits. Two palettes are not two structures. Keep the one that needs the least explanation.
- Match the opening to the job:

| The job | The opening |
|---|---|
| A recommendation or a conclusion | The answer and the fact that decides it, side by side |
| A comparison | The alternatives on the same visual basis, so the difference is seen and not rebuilt from prose |
| A trend or a benchmark | The relationship or the exception; the exact records come below |
| A calculator | The tool itself, when changing an assumption is the reader's main job |
| A landing page | What the product does, the main action, and one proof |
| A deck | The claim the room should leave with |
| A card | One statement that is complete at thumbnail size |
| A brief with no supported decision | The strongest supported state, limit, or open question. Do not invent a call to action |

- Choose the geometry before the components:

| The material | Show it as |
|---|---|
| Magnitude or rank | Position or length on a common scale |
| Change over time | Horizontal order and aligned positions |
| Parts of a whole | Proportion |
| A threshold or a range | Distance from a boundary |
| A process or a dependency | Connection and sequence |
| Qualitative alternatives | Aligned rows, or columns set in contrast |

- A table is for exact lookup, prose for one conclusion, and a chart for a relationship that is faster to see than to read. Having values is not a reason to draw bars.
- One focus at a time. Each screen or section has one main object, a few supporting ones, and open space that points at the main one. Vary the density along the piece and keep one visual grammar. Repeat a shape only for true peers.
- Findings that are not equal do not go into equal cells. Rank them, group them, or give the decisive one more room.
- Give the piece one organizing move that belongs to this material and could not be moved unchanged into another report: a comparison geometry, a threshold, a sequence, a diagram of this case, or the interaction itself. It has to explain the subject, not decorate it.
- End on the decision, the implication, the next step, or the open question. Sources and the footer follow quietly. A piece does not just stop after a ledger or a caveat.
- Scale the gesture to the job. In a report or a calculator, ambition shows as precision. On a hero, a statement slide, or a card, commit to one dominant move made of type size, proportion, and placement, and keep everything else quiet.
- When the piece feels timid, strengthen one relationship through proportion, line breaks, or where the evidence sits, and make the rest quieter. When the material is thin, improve the selection or the explanation and leave the gap honest. Never fill a gap with panels, borders, icons, fields of color, decorative charts, or effects.

Two tests before you build. Squint: the main claim or evidence is obvious and the reading path is stable. Blur the words: the layout still shows what leads, what belongs together, and what follows. If every block weighs the same, redesign.

## The look

The values for type, color, and spacing come from the project's own system. With none, they come from the `better-*` guides, except in a deck or a card, where the module of the piece sets sizes and margins. This kind of piece adds:

- **Authorship is real.** The piece carries the real name or mark of whoever signs it, once per view, where the eye starts or ends. Never redraw, recolor, or box a logo, never set another name beside it, and never imitate the look of a brand that is not the author.
- **Type before surfaces.** Build the hierarchy with size, weight, and space before boxes or color. Use few sizes. Peers share size, weight, and number format; never shrink one because its text is longer. Headings are in sentence case and state the claim or the reader's question, not the genre. Rewrite before you shrink. Monospace is for code, commands, paths, and identifiers.
- **Distance shows structure.** What belongs together sits closer. A heading sits nearer to what follows than to what precedes. A caption or a source sits next to what it qualifies. The same relationship gets the same distance everywhere. The values are in `guides/better-layout/GUIDE.md`.
- **Everything aligns** to a shared edge, baseline, or column line. Gutters are wide enough that two columns never read as one line. An empty rectangle left by a row that is not full is a layout fault, not breathing room.
- **Monochrome first.** Use color only when it carries meaning, such as a state, an action, or a data series, and pair it with a second cue. A number is not green because it is good news. No decorative gradients, glows, blobs, textures, glass, or shadows. A gradient is fine as a labeled data scale.
- **Few surfaces.** One continuous background. A box or a border is for selection, interaction, a warning, or a grouping that spacing cannot show. No card around every section, and no card inside a card.
- **Busy and loud are different faults.** When the piece is busy, remove, merge, or reorder content. When it is loud, lower the competing color, size, weight, and borders. Keep one anchor.
- **Still by default.** Motion only explains a change of state, keeps continuity, or confirms an action. Nothing waits for an animation to be readable, and the piece is complete with motion off.
- **Media is evidence.** Use a screenshot, a diagram, or a customer logo only when it was supplied and it proves or explains something. No stock images, decorative illustrations, or icons in colored tiles. When a visual is needed and none exists, show the thing itself from the supplied facts: the real command, a diff, a diagram of the mechanism. Never invent an interface state, terminal output, a metric, a flag, or a date to fill a picture.
- **Plain copy.** Concrete nouns and active verbs. Name every action with a verb and its object. No hype words, no rhetorical questions, no exclamation marks.

A strict modular grid, on request, is in `grid.md`.

## When requirements compete

Protect them in this order:

1. The supplied facts, formulas, units, qualifiers, and privacy limits.
2. The project's framework, routes, and design system.
3. The reader's question, the answer, and the evidence, clear at the first read.
4. Real authorship.
5. The fit to the piece: scale, density, and frame.
6. A composition that is specific to this material.
7. Responsive behavior and details.

## Habits to catch

When one of these appears, rewrite so that the element is no longer needed. Do not shrink it or mute it.

- An all-caps label above every heading, or decorative section numbers.
- A centered hero followed by a grid of cards, or a headline over a row of equal boxes, section after section.
- Metric boxes where one composed comparison would say more.
- A pill or a badge for ordinary metadata.
- Borders that repair a weak hierarchy, or a dark rounded box around every chart.
- Tiny grey text that makes the density fit.
- A chart that decorates, or that repeats what a number already said.
- Sections that restate the summary, the rationale, and the conclusion.
- Copy that narrates how the piece was made.

The opposite fault also counts: a sterile page of thin rules and empty margins. Restraint here means precise hierarchy, good type, clear evidence, strong alignment, and one deliberate tension.

## Check

Render the real result at the size it ships: a page at desktop and phone widths in both themes, every slide at its frame, every card at its pixel size and again at one third. Then review in this order, and fix the largest fault that affects the whole piece before the small ones:

1. The first read: does the opening carry the argument?
2. The fit to the piece, with the checks at the end of its module.
3. The language: could the least specialized reader explain the answer from the headings and captions? Did every qualifier survive?
4. The composition: one dominant object, no accidental empty space.
5. The type and the distances.
6. The evidence, with the checks in `data-charts.md`.
7. Restraint: what can be removed without losing meaning?
8. Themes and narrow widths.
9. Access: semantics, focus, labels, text alternatives.

Tell the user what you checked, what you could not render, and what is still open. Do not save the review to a file unless asked.

---
Written for mstack. The ideas come from Vercel's public `design.md`, version 2.3.0 (https://vercel.com/design.md). No text is copied, and nothing here speaks for that brand.
