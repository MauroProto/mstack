# Social card or link preview

A card is seen small, in a feed. It carries one statement and the author's mark: one headline, or one number with its label, or one quote with its attribution. A second idea is a second card. Use only supplied facts.

- **Canvas.** The size that was asked for. A link preview is 1200 × 630. Keep a margin of about 5% of the width, 60 to 64 px.
- **Mark.** On the margin, top left by default, about 14% of the width. Nothing beside it.
- **Set.** Cards made together share background, margin ratio, position of the mark and type roles.
- **Build.** For HTML captured as an image, make a frame of the exact size and capture at that size.

| At 1200 px wide | Size |
|---|---|
| Headline | 64 to 96 px: the largest that fits in three lines, line height 0.95 to 1.05 |
| Second line | 28 to 40 px |
| Anything else | 24 px or more |
| A lone number | Up to half the height of the canvas |

Never leave one word alone on the last line. Look at the export at one third of its size: the message still reads.

## The tags of the page

- One source of metadata per page. A framework's metadata API and a manual `<head>` together emit duplicates.
- `og:image` and `twitter:image` are absolute URLs. `og:url` equals the canonical. `twitter:card` is `summary_large_image`.
- A preview or staging deployment is `noindex`. A localized page is canonical to itself, not to the default language.
- Add JSON-LD only for content the page shows. Never invent a rating, a price or an organization.
- Test the card on the public URL. A crawler cannot read localhost, and platforms cache the first version they see.

---
Written for mstack.
