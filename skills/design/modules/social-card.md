# A social card, a link preview, a title card

A card is seen small, in a feed, next to competing content. It carries one statement and the author's mark. Remove everything else.

Read `reader-and-evidence.md` and `visual-system.md` first. In a card, the sizes and margins below win over the `better-*` guides; contrast still holds.

## The card

- **One message.** One headline, or one number with its label, or one quote with its attribution. A second idea is a second card. Use only the supplied facts: never add a command, a date, a label, or a product detail that the source does not have.
- **The canvas.** The exact pixel size that was asked for. A link preview is 1200 × 630. Keep a margin of about 5% of the width, 60 to 64 px at 1200, with all the content inside it.
- **The mark.** The author's mark sits on the margin, in the top left corner by default, at about 14% of the width of the canvas. Use a symbol alone only when the canvas is too small for the full mark. Nothing sits beside it: name the product or the section in the message.
- **The surface.** One solid neutral background: white, `#FAFAFA`, `#171717`, or black, with type in the main text color for that background. No accent color. No photograph, gradient, glow, texture, invented interface, or decorative grid. A card cannot follow its viewer's theme, so choose one.
- **The composition.** Left-aligned. The mark holds the top margin, and the message holds the bottom margin or sits right under the mark. The message is the only content, so it spans most of the width: if it uses less than half of the canvas, the type is too small. On a square or tall canvas, size the message to fill the height under the mark, with no empty band between them.
- **A set.** Cards made together share the background, the margin ratio, the position and relative size of the mark, and the type roles, even when their dimensions differ.
- **The build.** For HTML captured as an image, make a frame of the exact pixel size and capture at that size. The tags that point a page to its card are in `guides/fixing-metadata/GUIDE.md`, through `TECH.md`.

## Sizes at 1200 px wide

| Element | Size |
|---|---|
| Headline | 64 to 96 px: the largest size at which it fits inside the margins in three lines or fewer, with a line height of 0.95 to 1.05 and tight letter spacing, about -0.06em in a geometric sans |
| Second line | 28 to 40 px |
| Anything else | 24 px or more |
| A lone number | Up to half of the height of the canvas, with letter spacing of about -0.02em |

Balance the lines of the headline, and never leave one word alone on the last line. Use the heading weight, or up to 600 when the headline has to read at thumbnail size. Scale every value with the width of the canvas.

## Check

- Render at the exact size, then look at it at one third. Does the message read, and do the spaces between words stay open?
- Is there one message, with no fact that the source lacks?
- Is everything inside the margin, the headline on three lines or fewer, and no word alone on the last line?
- Is anything smaller than 24 px at 1200 px wide?
- Does a set share its background, margins, mark, and type roles?

Tell the user what you checked and what you could not. Do not save the review to a file unless asked.

---
Written for mstack. The ideas come from Vercel's public `design.md`, version 2.3.0 (https://vercel.com/design.md). No text is copied, and nothing here speaks for that brand.
