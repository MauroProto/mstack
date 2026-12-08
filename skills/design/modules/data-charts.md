# Charts, tables, and diagrams of data

For a chart, a table of data, or a diagram in a page, a report, or a slide, when the repo has no conventions of its own for them. In a repo that has a charting library and a style, those win and the rules about honesty still apply.

## A chart

- **One color leads.** The series or the bar the chart is about gets the color. Everything else is grey. A legend with eight colors means the chart has no point yet. A number is not green because it is good news.
- **Say the point in the title.** "Signups doubled after the redesign", not "Signups by month". Put the unit in the subtitle or on the axis.
- **Label directly.** Put the name at the end of the line or on the bar. A legend makes the reader look twice. Keep a clear lane for every label, so that no mark or line crosses its text.
- **The domain follows the data.** Compute the axis range from the values, with a little room. A bar chart starts at zero; a line chart does not have to.
- **Marks and pointer share one coordinate system.** Compute the hover target with the same scales that drew the marks, so the highlighted point is the one under the cursor at any size.
- **The tooltip is anchored to the mark,** not to the cursor, and stays inside the chart.
- **Numbers are aligned and formatted:** tabular figures, the same number of decimals, thousands separators, and dates the reader's locale expects.
- **It works without color:** a second cue (position, a label, a dash pattern) and enough contrast against the background.
- **It has a text equivalent:** a sentence with the finding, and the data in a table when it matters.
- **Its text reads in both themes.** A caption names a bar by its label, not by a shade such as "the darkest bar", because the shades swap between themes.
- **The caption says what to notice,** and what the chart does not show.
- **The main proof gets the room.** When a chart carries the argument, give it the width, the height, and the contrast for the first read. The decisive series, exception, or threshold has the strongest emphasis in both themes.

## An honest encoding

- Put the unit, the period, the population, and the basis of the comparison next to the evidence they qualify.
- A length starts at zero. When a zoomed range or a difference answers the question better, mark the view clearly as a range or a difference.
- Do not stretch a small difference with a cropped axis, and do not hide it between two bars that look the same. State the exact difference on the same basis.
- Bars that are peers share one scale, and the length of each one encodes its value. When that is not possible, use aligned numbers. A bar is never a divider or an ornament.
- When the bases differ, choose count or rate from the reader's question and say which one it is. A bar that shows a rate also shows its count and its base. Do not compare raw counts as if the bases were equal.

## Rows of bars

Lay out the set as one grid, not row by row. One lane holds the labels, one holds the plot, and one holds each column of values or notes. Every track starts and ends on the same lines, and only the fill changes. Use a parent grid or a subgrid, not columns sized by the content of each row. A row whose label changes the width of its plot is a bug.

On a narrow screen, the rows reflow before they scroll. Put the label and the value on one line and the bar under them, or drop a secondary column, so that every value is on screen at 390 px without scrolling sideways. Scroll the set inside its own box only when the reader has to look up many columns. The caption and the notes stay outside the box that scrolls, so that they wrap and are never cut.

## Marks and notes

- Bars, columns, tracks, stacked segments, area fills, and legend swatches have square corners. Rounded corners belong to controls and surfaces, not to data. A point may be a circle.
- Anchor every note to its mark. A value label is centered on its bar. An event on a chart of bars or bins is centered on the bar it falls in, with the exact time or value in its label.
- Mark an event on a time axis with a thin dashed vertical line through the plot, from the top to the baseline, behind the data, with its label at the top where nothing crosses it. A tick under the axis reads as an axis label.
- Mark a threshold or a target with a thin dashed horizontal line across the plot, labeled at one end.
- Every marker line in a chart has the same style: 1 px, in the secondary text color.
- When an arrow joins two values, such as before and after, give the arrow its own lane, centered between them. Set the first value flush right against the lane and the second flush left, so that the space on each side of the arrow is the same in every row.

## A table

- Use a semantic `<table>` with a caption, a head, a body, and `scope` on the header cells.
- A table takes the full width of its section, with the introduction above it. A table with five or more columns, or with headers that wrap, always does. Never clip or shrink a header to keep a column of prose beside it.
- Each header aligns like its cells: text to the left, numbers to the right, totals and placeholders included.
- One unit and one precision down a column. No precision that the measurement does not have.
- Body cells align to the first baseline of the row, also when one cell wraps. Only headers of several lines align to the bottom.
- The column of row labels is wide enough for short labels to stay on one line.
- Do not spend a column on a category that repeats down a run of rows. Group the rows, or split the table. Keep the column only when the reader sorts or filters by it.
- Put the columns in the order of the reader's lookup before you shrink or wrap anything.
- Normal density for a short table. Compact density is for dense lookup only.
- Highlight a recommended row only when the source supports the recommendation.
- At a narrow width, the table scrolls sideways inside its own box. It is not cut.

For a short comparison of qualities, use aligned columns with the same type roles and the same row starts. When the reader has to scan exact values row by row, use a table. A column that needs a different structure from the others is not their peer.

## A diagram

- Place the nodes on shared grid lines with equal gaps.
- Route the connectors horizontally and vertically, with right-angle turns, and never through a node or a label.
- Weight shows importance: the main path is the heaviest, and secondary paths are lighter or dashed.
- Use one arrowhead shape throughout: a solid triangle about three times as wide and four times as long as the stroke of its line. The line ends at the base of the head, and the tip touches the edge of its target.
- A label sits beside its connector, with clear space, never on it.
- A node is a plain rectangle. A decision may be a diamond.

## Check

Look at the result rendered, at the narrowest width the page supports, with the real data, including the empty case and one very large value.

- Does the geometry prove the claim in the title?
- Does every length start at zero, or say that it does not?
- Do rows of bars share the lines of the label, the plot, and the values? At 390 px, is every value on screen, and does the caption wrap?
- Does each header align like its cells, and is any short label wrapped while another column has room?
- Do all the arrowheads and marker lines match?
- Does anything repeat a number that the reader already has?

---
Written for mstack. The sections on honest encoding, rows of bars, marks and notes, tables, and diagrams take ideas from Vercel's public `design.md`, version 2.3.0 (https://vercel.com/design.md). No text is copied.
