# A piece that argues: the reader, the answer, the evidence

For anything made to inform or persuade someone outside the product: a report, a proposal, a benchmark, a comparison, a calculator page, a landing page, a slide deck, a social card. Read this first, then `visual-system.md`, then the module of the piece. For a screen of a product, use the `better-*` guides instead.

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
| Landing page or launch page | A visitor arrives cold and decides in seconds | What the product does, the main action, one proof | `landing-page.md` |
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

## Fit the project

- Keep the framework, the file structure, the routes, the component conventions, the build system, and the output form of the project. Edit the files that naturally own the experience.
- Do not force a filename, a single-file deliverable, raw HTML, or a new framework.
- When there is no project, choose the smallest web implementation that runs. Semantic HTML, CSS, and a little JavaScript are the fallback.
- The output form follows the request and the host: a web page, an HTML deck, a presentation file, or an image.
- In a project that has a design system, use its installed tokens, components, controls, and theme API. Do not add a parallel layer of classes or a second theme.
- In a project with a component library such as shadcn/ui, keep its stack and its configuration. Use its components only for behavior the piece needs, and check the scope, the theme, and the states of anything rendered in a portal. Keep a report rendered on the server, except for the controls that hold state.
- Do not add third-party JavaScript, a chart library, an icon kit, stock assets, analytics, or any other dependency without the user's agreement.

## The look

The shared visual system is in `visual-system.md`: authorship, the grid, type, vertical rhythm, words, color and surfaces, motion, media, access, and the default values. Read it before you build any of these pieces. A strict modular grid, on request, is in `grid.md`.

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

Do not ship any of these. When you catch one, rewrite so that the element is no longer needed; do not shrink it, mute it, or restyle it.

- All-caps or tracked labels above headings, kickers, overlines, and decorative section numbers.
- Em dashes.
- Decorative gradients, glows, blobs, stripes, textures, glass, or ornamental shadows.
- A generic centered hero followed by a grid of cards.
- Repeated metric boxes where one composed relationship would be clearer.
- A badge, a pill, or a rounded capsule for ordinary metadata, chart notes, or editorial labels.
- Cards inside cards, or borders that repair a weak hierarchy.
- A dark rounded rectangle around every chart or calculator.
- Arbitrary icon tiles, oversized icons, or mixed icon styles.
- Tiny muted prose, arbitrary font sizes, peers with different values of type, or baselines that do not align.
- A narrow table floating in a wide section, or a wide table squeezed into broken words.
- Decorative charts, visualizations that repeat each other, a legend in place of direct labels, or color without meaning.
- Repeated full-width bars that share no scale or show no visible difference.
- The same silhouette for every section, whatever question it answers.
- Recommendation, summary, rationale, and conclusion sections that say the same thing.
- Copy that narrates the process: how the page was organized, why a chart was chosen, how the fields of the source were renamed. Keep the short captions that state a takeaway or a limit.
- Visible theme controls, interface that exists only for print, stock imagery, fake screenshots, or brand marks used as decoration.
- The author's name typed beside a drawn symbol in place of the real mark.
- The name of a product, a team, or an event set beside the mark as an improvised lockup.
- Rounded bars, columns, tracks, or legend swatches in a chart.
- Arrowheads that differ in size or shape, sit off their line, or let the stroke show past the tip.
- Invented commands, interface states, dates, labels, or metrics that fill a visual.
- Hype words, rhetorical questions, and the cadence of a rebuttal.
- A report cut into slides: small type, paragraphs, a document header on every frame, or a table the room cannot read.
- A slide whose content is small and floats in the frame, with empty bands above and below, or with an empty lower half.
- A headline over a row of equal boxes, slide after slide or section after section.
- A landing page that reads as a memo, or a document that reads as a campaign.

Do not answer these by producing a sterile template of the opposite kind. Restraint here means precise hierarchy, excellent type, clear evidence, strong alignment, and one deliberate tension. It is not only black, white, thin rules, and large empty margins.

## Check

Render the real result when the tooling exists, at the size it ships: a page at desktop and phone widths in both themes, every slide at its fixed frame, and every card at its pixel size and again at one third. Look at the first screen, at the whole page, and at both themes, and check that the layout reflows.

Review in this order:

1. **The first read.** Is the author clear at once? If the reader saw only the first screen, would they remember the main relationship, the decision, or the tool, and not only the title or the mood?
2. **The fit to the piece.** Would a deck read from the back of a room, with one point per slide and nothing under the minimum size? On every slide, does the evidence cover at least two thirds of the height between the headline and the footer, and is anything still at its minimum size while the slide has room? Does a landing page show its headline, its action, and its proof on the first screen? Does a card carry one statement that survives at one third of its size? Did the frame, the density, or the type scale of another piece leak in?
3. **The language.** Can the least specialized reader named in the brief explain the answer after reading the headings and the captions? Is every unfamiliar term defined in plain words? Did the simplification keep every qualifier that matters, and avoid a claim broader than the source supports? Does the method describe the method that was chosen and its limits, not a diary of the work?
4. **The composition.** Is there one dominant object? Does each section move the argument forward? Is any empty space accidental?
5. **The type.** Are the roles consistent, the values of peers equal, the baselines aligned, the prose readable, the gutters unmistakable, and the vertical rhythm built on relationships instead of one uniform gap? Does each visible gap have one owner? Can you name the relationship behind every vertical distance, and is every heading closer to its own content than to the block above?
6. **The evidence.** Does the geometry prove the claim? Are the chart marks square, is every note centered on its mark, does every arrow sit centered between what it joins, and do all the arrowheads match? Do repeated rows share the exact lines of the label, the plot, the value, and the note? Are tables at full width? Does each header align like the cells of its column? Does a short row label wrap while another column has room? Does a repeated category waste a column? Is the default subset of an audit table neutral and declared? Are the chart labels clear? Is anything repeated without a new task for the reader?
7. **Restraint.** Can a surface, a border, a pill, an icon, a label, a color, a paragraph, or a section be removed without losing meaning, an affordance, or rhythm? Then remove it.
8. **Themes and reflow.** Do light and dark have the same hierarchy and contrast? Does the page recompose with no overflow and no wrapping letter by letter? At 390 px wide, is any table, command, or code block cut off instead of scrolling inside its own box?
9. **Trust and access.** Are the semantics, the focus, the labels, the text alternatives, the sources, the caveats, and the behavior of the interaction sound?

Fix the systemic fault with the highest impact, render again, and repeat until no known fault of look or use remains. Deliver the piece that was asked for, not a score, a diary of the process, a comparison log, or a critique of your own work. Tell the user what you checked, what you could not render, and what is still open. Do not save the review to a file unless asked.

---
Written for mstack. The ideas come from Vercel's public `design.md`, version 2.3.0 (https://vercel.com/design.md). No text is copied, and nothing here speaks for that brand.
