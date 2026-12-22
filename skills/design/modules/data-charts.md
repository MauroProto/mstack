# Charts, tables and diagrams

In a repo with a charting library and a style, those win. The rules on honesty still apply.

## Charts

- **The title says the point:** "Signups doubled after the redesign", not "Signups by month". The unit goes in the subtitle or on the axis.
- **One color leads.** The series the chart is about gets it and the rest is grey. A legend with eight colors means the chart has no point yet. A number is not green because it is good news.
- **Label directly,** at the end of the line or on the bar, in a lane that no mark crosses.
- **Lengths start at zero** and peers share one scale. A line chart may zoom. Mark any cropped range as a range. State a small difference as a number instead of stretching it.
- **Rates show their base.** When the bases differ, say whether it is a count or a rate, and give both. Distinguish missing data from zero.
- **One coordinate system** draws the marks and finds the hover target. The tooltip anchors to the mark, not to the cursor. Hover content has a keyboard path.
- **A caption names a bar by its label,** not by a shade such as "the darkest": shades swap between themes.
- **Bars, areas and swatches have square corners.** Rounded corners belong to controls.

**Rows of bars** are one grid with three lanes: label, plot and value. A long label that changes the width of its plot is a bug. At 390 px put the label and the value on one line and the bar under them, before you consider scrolling.

**Events and thresholds.** A thin dashed line through the plot, 1 px, behind the data, labeled at the end where nothing crosses it. All marker lines share one style.

## Tables

- A semantic `<table>` with a caption and `scope` on the headers. It takes the full width of its section.
- Each header aligns like its cells: text left, numbers right, totals included. Tabular figures, with one unit and one precision per column.
- Do not spend a column on a category that repeats down a run of rows. Group the rows.
- Order the columns by the reader's lookup before you shrink or wrap anything.
- On a narrow screen the table scrolls inside its own box. The caption and the notes stay outside it, so that they wrap.

## Diagrams

- Nodes on shared grid lines with equal gaps. Connectors run horizontally and vertically, never through a node or a label.
- One arrowhead for the whole diagram, about three strokes wide and four long. The line ends at the base of the head and the tip touches its target.
- The main path is the heaviest. A label sits beside its connector, not on it.

Render with the real data, the empty case, one very large value and a long label, at 390 px. Compare the plotted values and totals with the source.

---
Written for mstack.
