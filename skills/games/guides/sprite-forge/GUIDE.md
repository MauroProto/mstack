---
name: sprite-forge
description: Turn sprite sheets from an image model into aligned frames of equal size for a game, with numeric checks on scale and baseline that decide whether to regenerate the sheet.
---

# Sprite frames

Read `toolkit/README.md` and `references/execution-and-qa.md` before you run `toolkit/scripts/forge.py`. Fill the record in `references/character-art-direction.md` before you cut frames. `references/procedure.md` lists the steps.

- The script needs Python with Pillow. Installing it needs the user's go-ahead.
- The source sheet is a grid on flat `#FF00FF` from an image tool. A strip of one row is regenerated as a grid, never processed.
- The numeric checks decide. A failed check means regenerating the sheet, not fixing frames by hand.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
