# Charts, tables and diagrams

Match the encoding to the question and use the project's components. Include the unit, period, population, source and comparison basis. Keep uncertainty and exceptions near the affected values.

## Charts

- Use a zero baseline for lengths and a shared scale for peers. Label zoomed ranges and changes explicitly. Show numerators and denominators for rates. Distinguish missing data from zero.
- Label series directly where possible. Highlight what matters without relying on color alone. Format numbers consistently. Keep signs and units visible.
- Align bar rows on one grid. A long label must not change the plotting width. On phones, put label and value above the bar before considering horizontal scroll.
- Anchor notes and tooltips to the correct marks, using the same scale for drawing and pointer interaction. Keep notes legible at both ends. Label thresholds and events. Provide a keyboard path and a readable alternative to hover.

## Tables and diagrams

Use table semantics for lookup, with captions and scoped headers. Align numeric columns. Keep exact values and relevant precision. Preserve header relationships when adapting layouts. Confine horizontal scrolling to the table, leaving captions and notes outside.

For diagrams, show direction, label connections and preserve a logical reading order. Check labels against adjacent edges at the actual export size.

Compare plotted values and totals with the source. Test extreme values, empty states, long labels, zoom and narrow layouts such as 390 px. Inspect the exported result for clipped text, unequal scales and invisible marks.

---
Written for mstack. The sections on honest encoding, rows of bars, marks and notes, tables, and diagrams take ideas from Vercel's public `design.md`, version 2.3.0 (https://vercel.com/design.md). No text is copied.
