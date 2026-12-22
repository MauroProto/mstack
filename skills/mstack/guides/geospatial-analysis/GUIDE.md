---
name: geospatial-analysis
description: Intersect or measure polygon layers in GeoJSON with a checked coordinate system. Overlap areas, coverage, and pairwise sums against the union, with a script that can be replayed and a manifest of what it read.
---

# Geospatial overlay

Read `toolkit/README.md` and `references/execution-and-qa.md` before you run `toolkit/scripts/analyze.py`. The steps are: validate the inputs, intersect, reconcile the areas.

- The script needs Python with shapely and pyproj. Installing them needs the user's go-ahead. It reads GeoJSON only; for another format, ask for a GeoJSON export.
- Never guess a missing coordinate system. Measure areas in a projected system in metres, never in degrees or Web Mercator.
- When layers overlap, the sum of pairwise areas is not the area of the union. Report both.
- The fixture in `toolkit/examples/` is synthetic. Use it to test the setup, never as a finding.
