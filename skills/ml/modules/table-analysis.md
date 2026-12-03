# Analyzing a table

For a question about a CSV, a spreadsheet, a query result, or logs: anomalies, a trend, a comparison between groups, "is this difference real?".

1. **Load it with code** (pandas, SQL, or a spreadsheet tool) and print, before any claim: the shape, the column types, the nulls per column, the duplicate rows, and the minimum and maximum of the key columns. With no tool to run code, say so, and give no numbers.
2. **Every number in the answer comes from an output you can name.** Do not estimate a figure by reading the rows.
3. **A comparison carries** the n of each group, the size of the effect, and an interval or a named test with its assumptions. With five values per group, say that the result is fragile, and still compute it.
4. **Say how many segments you looked at.** Looking at twenty segments finds one that stands out by chance. Check the headline against its main subgroups: a total can move the other way from every part of it.
5. **Association is not cause.** Call something a cause only with a randomized or clearly identified design. Otherwise report it as association.

When the data is missing, ask for the smallest sample, schema, or query output that would answer the question. For a formal test or an effect size, `../guides/statistical-analysis/GUIDE.md` has the details.

---
Adapted from the quality bar of `omh-data-analysis` (rlaope/oh-my-hermes, MIT), reworded. See `../THIRD_PARTY.md`.
