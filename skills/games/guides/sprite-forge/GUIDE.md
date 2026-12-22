---
name: sprite-forge
description: Turn sprite sheets from an image model into aligned frames of equal size for a game, with numeric checks on scale and baseline that decide whether to regenerate the sheet.
---

# Sprite frames

Read `toolkit/README.md` and `references/execution-and-qa.md` before you run `toolkit/scripts/forge.py`. Fill the record in `references/character-art-direction.md` before you cut frames.

- The script needs Python with Pillow. Installing it needs the user's go-ahead.
- The source sheet is a grid on flat `#FF00FF` from an image tool. A strip of one row is regenerated as a grid, never processed.
- The numeric checks decide. A failed check means regenerating the sheet, not fixing frames by hand.
