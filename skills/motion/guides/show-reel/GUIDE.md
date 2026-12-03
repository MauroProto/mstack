---
name: show-reel
description: Produce a video from a brief. An explainer, motion graphics, kinetic type, a product or launch film, a reel captured from a game, with concepts, storyboard, art direction, narration and music, rendering, measured checks, and localized versions.
---

# Show reel

A production method for authored video, from a 20-second explainer to a product film. `references/craft-workflow.md` is the full method, and `toolkit/README.md` explains the renderer and the scripts.

1. Read `references/brief-and-locales.md` and `references/storyboard-and-evidence.md` before you propose visuals. Take the objective, audience, channel, duration, aspect ratio, fps, size cap, permissions, and tools from what the user gave. Ask only for facts you cannot recover, and label creative assumptions.
2. A UI on screen comes from the product's own render, never a look-alike. Every product fact on screen is copied from its source.
3. For a product, brand, or work film, compare at least three distinct concepts before you choose one.
4. Read `references/craft-workflow.md`, `toolkit/README.md`, and `references/renderer-adapter.md` before you choose tools. With no renderer available, say so: the video is not delivered.
5. Before export and delivery, read `references/assets-and-rights.md`, `references/render-qa-delivery.md`, and `references/source-package.md`. A check that did not run keeps the video on hold.

| The film is | Read before the scenes |
|---|---|
| Captured from a game or a simulation | `references/game-capture.md` |
| Kinetic typography for a launch or a teaser | `references/kinetic-type.md` |
| A 60 to 120 second launch film of a product you can run | `references/launch-film.md` |
| A shot list for a builder or a text-to-video model, or a remake of a reference video | `references/cut-sheet.md` |

- `toolkit/scripts/eleven.py` and `narrate.py` call ElevenLabs, and `codex_ref_image.sh` generates images with the Codex CLI. Each one spends the user's credits: name the call and its cost, and get a yes first.
- Never clone the voice of a real person.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
