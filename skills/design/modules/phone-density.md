# A screen used on a phone

For checking or building a screen that people use on a phone. A phone layout can break nothing and still be a poor tool: the first screen goes to headers and filters, and what the person came for sits below the fold. Judge two things and report them separately:

- **It does not break.** No sideways scroll of the page, no clipped label that carries meaning, no target too small to hit, no input that zooms the page.
- **It is usable at a glance.** The content the screen exists for is on the first screen, and a control used on every visit costs one tap.

## Measure the first screen

Pick one phone viewport, by default 390×844 CSS pixels, and name it. Read from the rendered page (the element's bounding box) the distance from the top where the first data row starts; on a page with no rows, the first action. A default limit of 300 pixels is a team convention, not a fact about phones; when the project sets another number, use that one. A first row below the limit is a finding even when nothing is broken: give the number and what sits above it.

## Fixes, in this order

1. Lay stacked filters and selects out in rows. Two or three short controls often fit on one line.
2. Shorten a label, or put it beside its control instead of above. Every control keeps a visible label.
3. Hide behind a button last, and only what is used rarely: a hidden control costs two taps.

Extend the responsive rule the project already has (a breakpoint, a container query, a shared layout class) before you write a second one.

## Sideways scroll is a failure

A hint to swipe, a fade at the edge, or a smaller font does not fix it. A wide table becomes stacked rows of label and value, or keeps the identifying columns with the rest behind a tap. A wide board becomes tabs, one column each. A region meant to scroll sideways, such as a chart or a code block, scrolls inside its own box.

## The usual breakages

- Text inputs at 16 pixels or more; below that, iOS Safari zooms the page on focus.
- `dvh` or `svh` for full-height sections, so the browser's collapsing toolbar does not cut the bottom.
- `env(safe-area-inset-*)` on bars fixed to an edge, so the notch or the home indicator does not cover them.
- A target that is too small grows its hit area, not its look: a pseudo-element that takes no layout space.
- A bar that hides on scroll moves with `transform`, not with `display` or `position`, so the text under it does not jump. With reduced motion, it shows or hides without sliding.

## How to look

Narrowing the window is not a phone check. Turn on touch and a mobile user agent in the browser session, so `(hover: none)`, `(pointer: coarse)`, and server-side device branches run. If you cannot, say that the capture checked width only. Capture the first viewport, not the full page, to judge a bar fixed to the bottom, and capture again after scrolling past its trigger.

Report what changed as before and after numbers at the named viewport (`first row: 514 → 311 px`, `3 rows of filters → 1`), the judgment calls, and the viewports and states you did not capture. "The filters are tighter" is not a result.

---
Adapted from `references/mobile-density-gate.md` of `omh-frontend` (rlaope/oh-my-hermes, MIT), reworded and shortened. Its measuring script is not included. See `../THIRD_PARTY.md`.
