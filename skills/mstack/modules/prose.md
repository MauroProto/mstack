# Prose

For docs, a README, a PR description, a commit message or a report. Follow the repository's template and the shape of its recent commits. Check what you document with `research.md`.

- Write the real symbol, file, flag or command, not a synonym.
- Be specific: not "schema changes can cause issues" but "a column rename fails the build".
- Put the condition or the warning before the step it guards. One instruction per sentence.
- One name for each thing. Every "it" and "this" points at one obvious noun.
- One mode per document: tutorial, how-to, reference or explanation. Split and link instead of mixing.
- A PR description is read in under a minute. Link the logs, do not paste them.

## Patterns to remove

Scan the finished draft and rewrite these. Keep the meaning.

- **Words.** additionally, crucial, delve, enhance, foster, landscape, pivotal, robust, seamless, showcase, tapestry, testament, underscore. "Serves as", "stands as", "boasts": say "is" or "has". "Utilize", "leverage": say "use". "In order to", "it's worth noting".
- **Weight without a number.** deeply, fundamentally, remarkably, significantly. Give the number or cut it.
- **Contrast for show.** "Not just X, but Y", "It's not X, it's Y", "Not X. Not Y. Just Z."
- **A question you answer at once.** "The result? Devastating."
- **Threes by reflex,** and "from X to Y" when they are not on a scale.
- **A trailing "-ing" phrase** that adds no fact: "ensuring…", "highlighting…".
- **Suspense and teaching voice.** "Here's the thing", "Let's break this down", "Think of it as".
- **Vague sources.** "Experts believe". Name the source or delete.
- **Announce, say, summarize.** Say it once. End on a fact or a plan, not on "In conclusion".
- **Stacked hedges.** State the uncertainty once, with what it depends on.
- **Formatting.** Dashes as connectors, bold on every term, a bold label that its own line repeats, emoji and arrows as ornament, a heading over two sentences.

## Invisible characters

Text pasted from a chat or a web page can carry zero-width characters that break search, diffs and comparisons. `python3 ../scripts/invisible_chars.py FILE` reports them and exits 1. `--fix` removes them. The path is relative to this file.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
