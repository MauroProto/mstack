# The PDFx JSON template model

A template describes the page top to bottom: a cursor moves down, each element draws and
(for most) advances the cursor. Lengths are **points** (A4 = 595 × 842 pt, 1 mm ≈ 2.835 pt;
usable width with default margins ≈ 481 pt). Colours are **hex without `#`** (`"2247C9"`).
`${path.to.value}` is replaced from the `data` JSON sent with the template.

The fastest start is a catalog entry (`GET /api/v1/templates/{name}`) with its data replaced.

## Structure — five top-level keys

```json
{
  "fonts":   ["titillium"],
  "options": { "header_height": 60, "margins": 40 },
  "header":  [ { "type": "paragraph", "value": "${company.name}" } ],
  "footer":  [ { "type": "paragraph", "value": "Page #PAGE# of #PAGES#", "options": { "alignment": "center", "fontSize": 8 } } ],
  "content": [ { "type": "paragraph", "value": "Invoice ${invoice.number}", "options": { "fontSize": 24, "fontWeight": "bold" } } ]
}
```

| Key | Role |
|---|---|
| `fonts` | Families to load; the first is the text font, the rest are fallbacks. Server catalog: `titillium` (with italics), `jetbrainsmono`, Liberation, Noto, iA Writer… Any other name is fetched from Google Fonts on first use (400/700, normal/italic). Uploaded `.ttf`/`.otf` families are available to the account that uploaded them. |
| `options` | Page format, margins, header band, background, watermark, accessibility (below). |
| `header` | Elements drawn in the band reserved at the top of every page. Never paginates: overflow beyond `header_height` spills. |
| `footer` | Elements of the bottom band on every page (`paragraph`, `hr`, `image`, `move`, `rect`, `line`, `ellipse`). May use `#PAGE#` and `#PAGES#`. |
| `content` | The body, laid out top to bottom and paginated automatically. |

## Document options

| Key | Default | Effect |
|---|---|---|
| `page` | `a4` | `a4`, `a5`, `a3`, `letter`, `legal` or `{ "width", "height" }` in points |
| `orientation` | `portrait` | `landscape` swaps width and height |
| `margins` | 56.693 (20 mm) | One number for all sides, or `{ "top", "right", "bottom", "left" }` |
| `header_height` | 0 | Height of the header band under the top margin. The footer sizes itself. |
| `background` | — | Page background colour |
| `backgroundImage` | — | `{ "src", "pages": "all" \| "first" \| "last" \| [1, 3], "opacity": 0–1 }` full-page image under the content; `opacity` 0.15 gives discreet letterhead |
| `watermark` | — | `{ "text", "angle": 45, "color", "fontSize": 96, "fontWeight": "bold", "front": false, "x", "y", "anchor": "center", "pages": "all" }`; `front: true` draws over the content |
| `tagged` | `false` | Tagged PDF (accessible, PDF/UA-1). Combines with Factur-X. |
| `lang` | `en-US` | Document language, e.g. `fr-FR` |

```json
"options": { "page": "a4", "margins": { "top": 90, "left": 60, "right": 60, "bottom": 70 },
             "header_height": 48, "watermark": { "text": "PAID", "front": true, "anchor": "top", "pages": "first" } }
```

## Elements

Every element has a `type`. Some advance the cursor (text, tables, lists, charts, boxes);
others draw in place and are positioned with `move` (rectangles, lines, images, QR, barcodes).

**paragraph** — wrapped, aligned text; advances the cursor. `options`: `alignment` (`left`,
`center`, `right`, `justify`), `fontSize`, `fontWeight` (`normal`, `bold`), `italic`, `mono`,
`color`, `underline`, `strike`, `lineHeight` (multiplier, 1.2), `spacing` (points added below),
`minSpaceBelow` (only start the block if that many points remain — avoids an orphan heading),
`link`, `linkTo`, `anchor`, `bookmark`, `bookmarkLevel`. Use `spans` instead of `value` to mix
styles on one line.

```json
{ "type": "paragraph", "value": "Invoice ${invoice.number}",
  "options": { "fontSize": 24, "fontWeight": "bold", "color": "2247C9", "spacing": 12, "minSpaceBelow": 80 } }
```

**spans** (rich text) — `text`, `fontSize`, `fontWeight`, `italic`, `mono`, `color`, `link`,
`underline`, `strike`; each span inherits the paragraph `options` for what it omits.

```json
{ "type": "paragraph", "options": { "fontSize": 12 }, "spans": [
  { "text": "Amount due: " },
  { "text": "${total.due_amount} €", "fontWeight": "bold", "color": "2247C9", "fontSize": 16 },
  { "text": "pay online", "link": "https://example.com/pay/${invoice.number}", "underline": true } ] }
```

**move** — relative cursor move: `{ "type": "move", "x": 0, "y": 24 }` (`y` positive = down).

**box** — container: lays out `content` with `padding`, paints `fill` and `border` at the
measured size, then advances. Boxes nest. A box cut by a page break loses its fill and border.

```json
{ "type": "box", "fill": "E8EDFB", "border": "DEDCD5", "borderWidth": 0.8, "radius": 4, "padding": 14, "gap": 16,
  "content": [ { "type": "paragraph", "value": "Payment", "options": { "fontWeight": "bold" } },
               { "type": "paragraph", "value": "IBAN ${payment.iban}", "options": { "fontSize": 9 } } ] }
```

**at** — places `content` at an absolute position (`x`, `y` from the top-left of the sheet,
`width` for composition) then restores the cursor. For a logo or a stamp at a fixed spot.

```json
{ "type": "at", "x": 40, "y": 120, "width": 220, "content": [ … ] }
```

**columns** — multi-column flow: `count` (1–6, default 2), `gap` (points, default 12). A
`page_break` inside jumps to the next column.

**page_break** — `{ "type": "page_break" }` ends the page (footer included) and starts a new one.

**image** — drawn at the cursor, does not advance it. `width` alone derives the height from
the ratio; both fit the image inside without distortion. `value` is an `http(s)` URL (needs
`options.fetch_images: true` in the call), a `data:` URI, or `brand:logo` (the account logo).
PNG, JPEG, WebP, GIF, SVG. `alt` feeds tagged PDFs.

```json
{ "type": "image", "value": "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' …>…</svg>", "width": 120, "alt": "Logo" }
```

**hr, rect, line, ellipse** — `hr` draws a rule across the width (or `width`) and advances.
`rect` (top-left at cursor), `line` (from cursor to `+dx, +dy`), `ellipse` (`rx`, `ry`) draw
without advancing. All accept `color` or `fill`/`border`, `borderWidth`, `dash` (`[3, 2]`);
`rect` accepts `radius`.

```json
{ "type": "hr", "color": "DEDCD5", "thickness": 0.5 }
{ "type": "rect", "width": 515, "height": 26, "fill": "E8EDFB", "radius": 4 }
{ "type": "line", "dx": 200, "dy": 0, "color": "B9B6AD", "width": 0.5, "dash": [3, 2] }
{ "type": "ellipse", "rx": 6, "ry": 6, "fill": "1F7A4D" }
```

**list** — bulleted or numbered; advances. `ordered` numbers from `start`, else `marker`
(default `•`). An item is a string or `{ "text" | "spans", "list": { … nested … } }`.
`indent`, `spacing`, `options` (as a paragraph).

```json
{ "type": "list", "ordered": true, "items": [ "Check the buyer's SIRET",
  { "text": "Send", "list": { "items": [ "the PDF invoice", "the Factur-X XML" ] } } ] }
```

**chart** — `kind`: `bar`, `line`, `pie`, `donut`; `width` × `height` pt, optional `title`;
advances. Points come from a data binding (`data` names an array, `label` and `value` the
fields) or inline `points`. Several series: `values: [ { "field", "name", "color" } ]`,
`mode: "stacked"`. `colors`, `legend`, `axis`, `gridlines`.

```json
{ "type": "chart", "kind": "bar", "title": "Revenue by month", "data": "months", "label": "name", "value": "revenue", "gridlines": true, "width": 460, "height": 160 }
{ "type": "chart", "kind": "donut", "width": 300, "height": 160, "legend": true, "points": [ { "label": "Rent", "value": 1200 }, { "label": "Salaries", "value": 3400 } ] }
```

## Tables and cells

`table` is a grid of cells. With `data`, the single row in `rows` is repeated for each item
of the named array, and `${field}` reads the current item first, then the root.
`header_columns` repeats on every page; `footer_columns` closes the table and repeats before
each internal page break (subtotal carry-over). **Column widths must fit the usable width**
(481 pt by default in A4).

```json
{ "type": "table", "data": "items",
  "header_columns": [
    { "text": "DESCRIPTION", "width": 281 }, { "text": "QTY", "width": 50, "alignment": "right" },
    { "text": "UNIT", "width": 75, "alignment": "right" }, { "text": "AMOUNT", "width": 75, "alignment": "right" } ],
  "rows": [ [
    { "text": "${name}", "width": 281 }, { "text": "${quantity}", "width": 50, "alignment": "right" },
    { "text": "${unit_price}", "width": 75, "alignment": "right" }, { "text": "${amount}", "width": 75, "alignment": "right" } ] ],
  "options": { "header": { "fillColor": "2247C9", "textColor": "FFFFFF" }, "stripe": "E8EDFB", "padding_x": 6, "padding_y": 7 } }
```

| Cell key | Effect |
|---|---|
| `text` or `content` | Plain text cell, or a rich cell stacking `{ "type": "text" }` lines and `{ "type": "image" }` |
| `width` | Points. Columns without a width share the remainder. |
| `alignment`, `valign` | `left`/`center`/`right`, `top`/`middle`/`bottom` |
| `fontSize`, `fontWeight`, `color` | Cell text style |
| `fill` | Cell background, painted over the stripe: total rows, highlights |
| `colspan`, `rowspan` | Horizontal merge (summary rows) / vertical merge (literal `rows` only) |
| `borderSides`, `borderColor` | `{ "top": true, "bottom": false, … }`; no `borderSides` = no border |
| `options.stripe` | Zebra striping (table) |
| `options.header` | `fillColor`, `textColor`, `borderColor` of the header band |
| `watermark` | Stamp centred on this table only (`PAID`, `CANCELLED`) |

Total row example:

```json
{ "rows": [ [ { "text": "TOTAL DUE", "colspan": 3, "alignment": "right", "fontWeight": "bold" },
              { "text": "${total.due_amount} €", "alignment": "right", "fill": "E8EDFB", "fontWeight": "bold" } ] ] }
```

## Flow control — repeat, if, unless

`repeat` lays out `content` once per item of the `data` array, `${field}` resolved on the
current item then the root. Repeats nest (sections → lines, with a subtotal per group).

```json
{ "type": "repeat", "data": "sections", "content": [
  { "type": "paragraph", "value": "${title}", "options": { "fontWeight": "bold", "minSpaceBelow": 60 } },
  { "type": "table", "data": "lines", "rows": [ [ { "text": "${name}", "width": 380 }, { "text": "${amount}", "width": 100, "alignment": "right" } ] ] },
  { "type": "paragraph", "value": "Subtotal ${subtotal}", "options": { "alignment": "right" } } ] }
```

`if` / `unless` render `content` according to `when` (a data path); with `equals` it is a
string equality, otherwise truthiness (absent, empty, `false`, `0`, `null` are false).
`else` is the other branch.

```json
{ "type": "if", "when": "paid", "equals": "true",
  "content": [ { "type": "paragraph", "value": "PAID" } ],
  "else":    [ { "type": "paragraph", "value": "Balance due: ${total.due_amount} €" } ] }
{ "type": "unless", "when": "items", "content": [ { "type": "paragraph", "value": "No lines." } ] }
```

## Interpolation and page tokens

| Form | Effect |
|---|---|
| `${a.b.c}` | Dotted path into `data`. A missing path renders empty, with a warning. |
| `$${…}` | Prints a literal `${…}` |
| `#PAGE#`, `#PAGES#` | Page number and total, replaced after pagination (header, footer and body, `value` form only) |
| `#PAGE_OF:anchor#` | Page of the paragraph carrying `"anchor": "anchor"`. With `linkTo`, a clickable table of contents with real page numbers. |

```json
{ "type": "paragraph", "value": "Services ..... p. #PAGE_OF:sec-details#", "options": { "linkTo": "sec-details" } }
{ "type": "paragraph", "value": "Services", "options": { "anchor": "sec-details", "bookmark": "Services", "bookmarkLevel": 1 } }
```

## QR codes

`qr` draws a square QR of side `width` pt at the cursor without advancing it (place it with
`move` or inside `at`).

- `kind: "text"` encodes `value` after interpolation — a URL, an order id, a vCard.
- `kind: "epc"` encodes a SEPA credit transfer (GiroCode EPC069-12): the customer scans it
  in a banking app and beneficiary, IBAN, amount and reference are prefilled. EUR only,
  331-byte payload max; invalid data skips the QR with a warning.

| EPC field | Notes |
|---|---|
| `name` | Beneficiary, required, 70 chars max |
| `iban`, `bic` | IBAN required (34 max); BIC optional in the EEA |
| `amount`, `currency` | Decimal amount (0.01–999 999 999.99), currency `EUR`. Without an amount the payer types it. |
| `remittance` | Free reference, typically the invoice number, 140 max |
| `purpose` | 4-character purpose code, optional |

```json
{ "type": "qr", "kind": "text", "value": "https://example.com/invoices/${invoice.number}", "width": 80 }
{ "type": "qr", "kind": "epc", "width": 110, "name": "${payment.name}", "iban": "${payment.iban}", "bic": "${payment.bic}",
  "amount": "${payment.amount}", "currency": "${payment.currency}", "remittance": "${payment.remittance}" }
```

With the typed invoice, `payment.*` is provided as soon as the seller has an `iban`.

## Barcodes

`barcode` rasterises a 1D code of `width` × `height` pt at the cursor without advancing.
`value` is interpolated; `humanReadable: true` prints the value under the bars. An invalid
value skips the barcode with a warning, without failing the render.

| symbology | Accepted value | Use |
|---|---|---|
| `code128` | Any printable ASCII, any length | Internal references, order numbers |
| `ean13` | 12 digits; the check digit is computed | Retail products, GTIN-13 (pass the first 12 digits of a 13-digit GTIN) |
| `ean8` | 7 digits; check digit computed | Small packaging |
| `code39` | Upper case, digits, `- . $ / + %` space | Logistics, inventory, badges |

```json
{ "type": "barcode", "symbology": "ean13", "value": "${product.gtin}", "width": 160, "height": 60, "humanReadable": true }
{ "type": "move", "y": 70 }
{ "type": "barcode", "symbology": "code128", "value": "ORD-${order.id}", "width": 220, "height": 56, "humanReadable": true }
```

One barcode per table row goes in a rich cell (`content`); outside a table, chain `barcode`
then `move` by the height.

## Fonts and colours

`fonts` names the text family; bold, italic and bold-italic come from the same family when
it provides them. `mono` uses the first monospace font loaded. Three sources, no setup:
the server catalog (`titillium`, `jetbrainsmono`, Liberation Sans/Serif/Mono, Noto Sans,
iA Writer…), Google Fonts (any other family, fetched and cached on first use; an unknown
family falls back to Titillium), and uploaded `.ttf`/`.otf` files named `Family-Regular.ttf`,
`Family-Bold.ttf`, `Family-Italic.ttf`, `Family-BoldItalic.ttf` (dashboard → Mes polices).

```json
{ "fonts": ["Liberation Serif"], "content": [ … ] }
{ "fonts": ["Open Sans"], "content": [ … ] }
```

**A character the font cannot draw is removed from the document** — not boxed, removed —
and the render still succeeds. Titillium covers Latin (Polish and Romanian included) but
**neither Greek nor Cyrillic**. The API reports it in `warnings` / `X-Pdfx-Warning` and
names a suitable family: `Liberation Sans` and `Noto Sans` cover both.

Colours are hex without `#`, except inside embedded SVG where `#` or `%23` both work.
Table text stays black: accents come from bands, stripes and rules. To recolour a catalog
template without editing it, use `options.theme` in the call.
