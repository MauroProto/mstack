# Prose

For docs, a README, an RFC, a PR description, or a commit message. Write so that a tired engineer understands on the first read.

- Cut every word that does no work.
- Use the short, everyday word.
- Write the real symbol, file, flag, or command name, not a synonym for it.
- Be specific: not "schema changes can cause issues" but "a column rename fails the build".
- When a rule below makes a sentence worse, fix the sentence another way or leave it alone.

## Check before you document

Before you document something as available, check three things for the version the document targets:

1. It is exported from the public entry point. Trace the re-export to the definition.
2. The implementation does what the sentence says. Read the defaults, the branches, and the errors.
3. It is in the published release, not only in the current checkout.

The checkout, the installed dependency, and the published release can differ. When the code and the existing documentation disagree, report the discrepancy.

## Pick one mode per document

Split and link instead of mixing modes.

- **Tutorial.** Learning by doing. Say what the reader will build. Every step produces a visible result, and you say what they should see.
- **How-to.** Steps to a goal. Assume competence. Name the guide by the task.
- **Reference.** Facts for lookup. Dry, complete, and shaped like the thing it describes.
- **Explanation.** One bounded topic: design decisions, history, constraints, alternatives. Opinion belongs here and nowhere else.

A PR description or a commit message is a briefing that a reviewer reads in under a minute. Link logs and tables. Do not paste them. Before a commit message, read the last twenty commits that are not merges (`git log -20 --no-merges`) and follow their subject shape and trailers.

## Sentences

- Talk to the reader as "you", in the present tense.
- Say who does what. Use the passive only when the actor is unknown or beside the point.
- Write instructions as commands. Put the condition or the warning before the step it guards, and the common case first.
- One instruction per sentence. One thought per sentence everywhere else. Split an instruction longer than about 20 words and any other sentence longer than about 25.
- Keep "the", "a", and "that". Keep "only" and "not" next to the word they change.
- Make every "it", "they", and "this" point at one obvious thing.
- Call each thing by one name everywhere.
- Mix sentence lengths. Keep a long sentence that carries one thought.
- Headings carry the point, in sentence case. Use numbered lists for sequences and bullets for everything else.
- Put code in code font. Make every count true at the commit that lands it.

## Patterns to remove

Scan a finished draft for these and rewrite. Preserve the meaning and the intended tone.

**Words**

- AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, tapestry, testament, underscore, vibrant.
- Adverbs that claim weight: quietly, deeply, fundamentally, remarkably, arguably. Cut the adverb or give the number.
- "Serves as", "stands as", "boasts", "features". Say "is" or "has".
- "Utilize", "leverage". Say "use".
- A metaphor noun where a concrete word exists: "north star", "flywheel", "nexus". A term that names a real thing in the domain stays: a vector is a vector, and a test harness is a harness.
- Filler: "in order to", "it is important to note that", "it's worth noting".
- Vague attribution: "experts believe". Name the source or delete.
- An invented label that sounds analytical: "the supervision paradox". Make the argument.

**Sentences**

- "Not just X, but Y", and its countdown form "Not X. Not Y. Just Z." State the point.
- A question you answer at once: "The result? Devastating."
- Ideas forced into threes.
- "From X to Y" when X and Y are not on a real scale.
- A trailing "-ing" phrase that adds no fact: "highlighting...", "ensuring...".
- The same sentence opening repeated in a row.
- A run of short fragments set apart for emphasis.
- A list written as prose: "The first... The second... The third...".

**Tone**

- False suspense: "Here's the thing", "Here's what most people miss".
- Teaching voice: "Let's break this down", "Think of it as...", "Imagine a world where...".
- Praise or agreement openers, and chatbot closers such as "I hope this helps".
- Stakes inflation: "This will reshape how we think about everything."
- "The truth is simple", "The real story is". Prove it.
- "Despite these challenges...", followed by a dismissal.
- Hedges stacked on one claim. State the uncertainty once, with what it depends on.

**Structure**

- Announcing, saying, then summarising, at every level.
- One point restated across many paragraphs. Say it once.
- "In conclusion", "To sum up", and generic closings. End on a specific fact or plan.
- One metaphor carried through the whole piece.
- A stack of historical analogies in place of an argument.

**Formatting**

- Em dashes, en dashes, or hyphens used as dashes. Use a period or a comma.
- A colon in the middle of a sentence as a connector. A colon goes before a list or an example.
- Bold on every term, and a bold label that restates its own line.
- Decorative emoji, arrows, and Unicode ornaments. Use straight quotes.

## Invisible characters

Text pasted from a chat window or a web page can carry zero-width spaces and other invisible characters that break search, diffs, and string comparison. Before you hand over text that will be published or pasted elsewhere, run the bundled script. It uses only the Python standard library and makes no network calls.

```sh
python3 ../scripts/invisible_chars.py FILE...        # report; exit 1 if anything would be removed
python3 ../scripts/invisible_chars.py --fix FILE...  # remove in place
```

The path is relative to this file. The script reads UTF-8 only and refuses anything else. It leaves non-breaking spaces alone, and it keeps joiners and variation selectors that are part of an emoji or of a non-Latin word. It reports direction controls and removes them only with `--strip-bidi`.

---
Adapted from `unslop` and `technical-writing` (pstack, MIT), `no-tropes` (OutThisLife/brooklyn-skills, MIT), and `clean-user-facing-text` (guillaumemeyer/watermarks-remover, MIT). The check before documenting is adapted from `technical-writer` (vercel-labs/deepsec, Apache-2.0) and reworded here. Reading the log before a commit message is adapted from `omh-commit-pr-authoring` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
