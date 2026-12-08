# A slide deck

Slides support a speaker. Each one is seen for seconds, from the back of a room, while someone talks. So: fewer words, larger type, one point at a time. What the audience has to study goes in an appendix or in a document.

Read `reader-and-evidence.md` and `visual-system.md` first. In a deck, the sizes and margins below win over the `better-*` guides; contrast and text alternatives still hold. When the repo or the user has a deck template, its frame and its type win, and the rules about content still apply.

## The deck

- **The frame.** 16:9, designed at 1920 × 1080, every slide the same size. A margin of at least 96 px on every side. One set of margins and column lines for the whole deck, so that titles, content, and footers do not move from slide to slide.
- **The arc.** Setup, evidence, synthesis, and a close on the decision, the next step, or the question. Plan about 8 to 12 slides for a talk of 15 minutes and 6 to 10 for an executive decision. When the room has to decide, state the conclusion first and give the ask a slide of its own. Exact tables and method notes go in an appendix after the closing slide.
- **One point per slide.** The headline states the point as a sentence the speaker could say aloud, in sentence case, on two lines at most. The rest of the slide is the evidence for that sentence, not the sentence again. More than about four short items or 40 words means two slides. No paragraphs. The script goes in the presenter notes, when the format has them.
- **Fill the frame.** A slide is a fixed frame, not a page that takes its natural height. Build it as three rows: the headline on the top margin, a body that takes all the remaining height, and the footer on the bottom margin. The evidence covers at least two thirds of the height of the body. Get there by scale, not by adding content: draw the chart or the diagram to the full body, with its bars, rows, and labels sized to match; let the rows of a table share the height; set a number or a short list at the top of its size range. Evidence that covers less than half of the body, with empty bands around it, is too small: enlarge it, or drop the headline and make it a statement slide. If the content does not fit at the minimum sizes, split the slide.
- **Kinds of slide.** Title, statement, single number, evidence, comparison, quote, code, section break, closing. Change the kind with the content and hold the grid. A deck where every slide is a headline over a row of boxes has one kind.
- **One theme for the whole deck,** chosen from the room, because a deck cannot follow its viewer. A dark background with light type for a stage or a dim room. A light background for a bright room, a shared screen, or a deck that will be read or printed. When the setting is unknown, ask; without an answer, use dark. One inverted slide may mark a turn, such as a section break or the ask. An accent color appears only when it carries meaning.
- **Authorship.** The title slide carries the author's name or mark. Every other slide carries one small mark in the same corner of a quiet footer. The deck title and the slide number, if shown, sit together in the opposite corner. Never two marks on one slide, and no document header on a slide.
- **Evidence.** Charts and tables follow `data-charts.md`: the bar or the series that the slide is about leads, and the rest is grey. One chart or comparison per slide, with about six marks at most, labeled directly, and the unit and basis in one caption line. Simplify the chart for the room and keep the exact values in the appendix. The caveat that changes how to read a claim stays on the same slide as the claim.
- **The build.** Use the output the user asked for: an HTML deck, a presentation file, or images. In HTML, each slide is a frame of fixed size that scales to the window as a whole, not a page that reflows. Slides are still. Reveal in steps only to pace an argument.

## Sizes at 1920 × 1080

| Element | Size |
|---|---|
| Slide headline | 64 to 72 px |
| Statement slide | 96 to 112 px |
| A single number | 200 to 250 px |
| Body and list text | 32 to 40 px |
| Chart labels, axis ticks, captions, table text | 28 px or more. Split an appendix table over several slides before you shrink it |
| Code | Monospace, 28 px or more. Show only the lines that matter. Put before and after on separate slides when both do not fit |
| Footer, slide number, source line | 20 to 24 px. Nothing smaller appears on a slide |

The sizes are ranges. The lower end is for a slide that is full; when the body has room, use the upper end. Headlines use the heading weight and tight letter spacing, about -0.06em in a geometric sans. Type above 96 px and large numerals use -0.02em to -0.04em. Check it against the typeface. For a frame of another size, scale every value with it.

## Check

Render every slide at its frame.

- Read the headlines alone, in order. Is the argument whole?
- Does each slide make one point, with a headline of two lines at most and about 40 words at most? Is any number split from its unit at a line break?
- Is anything smaller than 20 px, or any chart or table text smaller than 28 px?
- Does the evidence cover two thirds of the body? Is anything at its minimum size while the slide has room?
- Flip through quickly. Do the titles and footers stay in place?
- Is any slide a page of a report: paragraphs, a small table, a document header?
- Shrink a slide to a quarter of its size on screen. Can you still read the headline?
- Does the contrast hold in the chosen theme?

Tell the user what you checked and what you could not. Do not save the review to a file unless asked.

---
Written for mstack. The ideas come from Vercel's public `design.md`, version 2.3.0 (https://vercel.com/design.md). No text is copied, and nothing here speaks for that brand.
