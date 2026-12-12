---
name: jury
description: "Collect evidence about a website as a visitor sees it: screenshots on desktop and on a throttled phone, load and layout measurements, axe violations, tab order, hover feedback, and a static audit of metadata and SEO."
---

# Evidence about a site

Two scripts that measure a site without reading its code. Use them to judge a site, yours or someone else's, from what the browser shows.

They need Node 20 or later and Playwright. If the project already has Playwright, run them from there. If not, ask before installing anything, and install outside the project.

```bash
node <this folder>/scripts/shoot.mjs <url> --crawl --nav --out <dir>/shots
node <this folder>/scripts/audit.mjs <url | build-dir> > <dir>/audit.txt
```

- `shoot.mjs` takes one page of each type plus the 404. For each: desktop at 1440 px, a phone at 390 px with a 4x slower CPU and slow 4G, reduced motion, keyboard focus frames, pairs of rest and hover, and frames of a page transition. It writes `report.json` and `summary.json` with LCP, CLS, FPS, console errors, failed requests, axe violations, and the tab order.
- `audit.mjs` checks semantics, metadata, page weight, and leftover placeholders. It exits with code 1 when it finds a FAIL. That is a finding, not a broken run.
- `serve.mjs <dist>` serves a static build. Measure a production build, never a dev server.
- When the project has no `axe-core`, `shoot.mjs` downloads one pinned version from a CDN and checks its hash. Say so before the run.
- The crawl is light: at most 40 pages for the audit and 8 page types for screenshots. Do not raise the limits on a site the user does not own. A page behind a login cannot be measured.

Before you use the evidence, open the first screenshot and `summary.json`. A bot challenge, a login wall, or a blank frame means there is nothing to judge.

Report what was measured, with the file or the field behind each statement. Say what stills cannot show: how motion feels, and sound.
