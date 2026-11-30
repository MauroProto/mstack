# A modular grid

For a poster, a report, an editorial page, or a slide, when the user asks for a strict grid. On request only.

## Build it from the type

1. **Start from the body text.** Choose the size and the line height. The line height is the baseline unit: every vertical measure on the page is a multiple of it.
2. **Columns.** Choose a count that divides in several ways: 12 for a wide page, 6 or 4 for a narrow one. The gutter is one or two baseline units.
3. **Rows.** Divide the height into fields of a whole number of baseline units, with a gutter of one unit between them. A page with columns and no rows is not a modular grid.
4. **Margins** are multiples of the baseline unit, and the bottom margin is the largest.

## Place things on it

- Every block starts on a column line and on a row line, and spans whole columns and whole fields.
- Every text block sits on the baseline grid. A heading's line height is a multiple of the unit, so the text under it lands back on a baseline.
- An image fills whole fields. Crop the image to the field; do not resize the field to the image.
- Use few sizes: two or three type sizes, one or two weights.
- Leave fields empty. The empty fields are what make the filled ones read as placed.

## Check the vertical positions

A grid that accepts any vertical position is only columns. After the layout is built, measure it:

- the top of every block, minus the top margin, is a multiple of the row height plus its gutter;
- the distance between the baselines of any two text lines in different columns is a multiple of the baseline unit.

Turn on an overlay of the grid and look, at the final size. Report any block that is off, and by how many pixels.

---
Written for mstack.
