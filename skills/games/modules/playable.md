# Is the game playable?

For a browser game or an interactive scene, before you say it works. A clean layout and a good still frame do not show that it boots, answers input, or keeps running. Take four captures from the revision you are checking.

| Check | Capture | Passes when |
|---|---|---|
| Boots | The first frame, exactly as booted | It is not blank and not one flat color |
| Answers input | One frame before and one after the input the game advertises (a key, a click, a touch) | They differ where the input should move something. A clock or a particle layer that changes elsewhere does not count |
| Keeps running | Two frames a few seconds apart while idle, when the game has a loop | The thing that should move, moves. Background animation alone does not count |
| Clean console | The console output across boot and the input | No errors. List the warnings |

A check with no capture is not passed. Reading the code, or another model's description of a frame, never passes one: look at the image yourself. A failing capture gets the smallest fix and a new capture.

A headless browser without a GPU may have no WebGL context. Record that as the environment, not as a blank frame, and run the check again where a context exists.

---
Adapted from `references/playable-check.md` of `omh-visual-qa` (rlaope/oh-my-hermes, MIT), reworded and shortened. See `../THIRD_PARTY.md`.
