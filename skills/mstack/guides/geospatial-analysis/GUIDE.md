---
name: geospatial-analysis
description: Intersect or measure polygon layers in GeoJSON with a checked coordinate system. Overlap areas, coverage, and pairwise sums against the union, with a script that can be replayed and a manifest of what it read.
---

# Geospatial overlay

Read `toolkit/README.md` and `references/execution-and-qa.md` before you run `toolkit/scripts/analyze.py`. `references/procedure.md` lists the three steps: validate, intersect, reconcile.

- The script needs Python with shapely and pyproj. Installing them needs the user's go-ahead. It reads GeoJSON only; for another format, ask for a GeoJSON export.
- Never guess a missing coordinate system. Measure areas in a projected system in metres, never in degrees or Web Mercator.
- When layers overlap, the sum of pairwise areas is not the area of the union. Report both.
- The fixture in `toolkit/examples/` is synthetic. Use it to test the setup, never as a finding.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
