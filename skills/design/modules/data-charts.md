# Charts of data

For a chart in a page or a report, when the repo has no charting conventions of its own.

- **One color leads.** The series or the bar the chart is about gets the color. Everything else is grey. A legend with eight colors means the chart has no point yet.
- **Say the point in the title.** "Signups doubled after the redesign", not "Signups by month". Put the unit in the subtitle or on the axis.
- **Label directly.** Put the name at the end of the line or on the bar. A legend makes the reader look twice.
- **The domain follows the data.** Compute the axis range from the values, with a little room. A bar chart starts at zero; a line chart does not have to.
- **Marks and pointer share one coordinate system.** Compute the hover target with the same scales that drew the marks, so the highlighted point is the one under the cursor at any size.
- **The tooltip is anchored to the mark,** not to the cursor, and stays inside the chart.
- **Numbers are aligned and formatted:** tabular figures, the same number of decimals, thousands separators, and dates the reader's locale expects.
- **It works without color:** a second cue (position, a label, a dash pattern) and enough contrast against the background.
- **It has a text equivalent:** a sentence with the finding, and the data in a table when it matters.

Check it at the narrowest width the page supports, with the real data, including the empty case and one very large value.

---
Written for mstack.
