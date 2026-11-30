# Motion across a cut

For a video made of several shots, built in code. It covers what happens at each cut, a demo cursor, and captions.

## At each cut

The way shot A leaves decides how shot B enters.

- **Same axis.** A shot that leaves along x is followed by one that enters along x.
- **Same direction.** Never mirror. In depth, the direction is the sign of the change of scale: growing is a push, shrinking is a pull. A shot that shrinks away, followed by one that grows from small, is a mirror. It is the commonest mistake, because growing from small is the default entrance.
- **Same speed.** Cut in the middle of the motion on both sides. The exit eases in (`power4.in`) and the entrance eases out (`power4.out`), over the same distance and the same duration.

Values that work at 1920 px wide:

| | Value |
|---|---|
| Sideways travel at a cut | about 12% of the frame (230 px), never the full width |
| Push | exit scale 1 → 1.2, entrance 0.75 → 1 |
| Pull | exit scale 1 → 0.8, entrance 1.25 → 1 |
| Peak blur on text | 10 px. At 20 px the letters smear and the cut reads as a glitch |
| Peak blur on a full-frame surface | 18 to 20 px. Less reads as a rendering fault |

Use the same peak blur on both sides of the cut. Blur the wrapper, never its children.

Inside a shot, nothing oscillates while it rests, and a beat of stillness comes before the high point. The stage background is opaque (see `shot-direction.md`).

## A demo cursor

A cursor at real size disappears in a video. Make it a visible actor.

- Size: `7cqw` on a full-frame shot (about 134 px at 1920); 4.6 to 5.5 `cqw` inside a mock-up. Never smaller.
- One arrow shape for the whole film, with a soft drop shadow, above all content.
- The transform origin is the tip, so a scale on click does not move the point it points at.
- It enters from outside the frame, travels to the target, and clicks: 100 ms down, 220 ms back up. The click is what causes the next thing to happen.

## Captions

- Captions are an overlay on top of the film. Do not reserve a band for them or shift the composition up to make room.
- Most spoken text is a plain lower-third line. A single big word behind the subject is a peak: at most one per beat, never two on screen together.
- Filler words and false starts are not shown.

---
Adapted from the `motion-doctrine`, `cut-the-curve`, `oversized-cursor`, and `captions-overlay` skills (heygen-com/hyperframes, Apache-2.0), merged and reworded. Everything tied to its engine is left out: the ledger, the seam stamp, and the seam gate. See `../THIRD_PARTY.md`.
