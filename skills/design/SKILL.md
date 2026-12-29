---
name: design
description: UI, forms, accessibility, layouts, visual reviews, unslop cleanups, landing pages, dashboards, reports, charts and slides. Skip plain typo fixes.
---

# design

Follow the brief and existing design system. Treat aesthetic defaults as options. Preserve accessibility, states, focus, contrast and reduced motion. Inspect the render at target sizes, report gaps and keep audits read-only.

## Every screen or page

- Build, restyle, review or clean up → read `guides/unslop-ui/GUIDE.md` whole, besides the file below that fits. Where they differ, accessibility wins, and an action that cannot be undone keeps its confirmation.

## Product UI

- State → `modules/ui-state.md`. Mobile → `modules/phone-density.md`. CLI → `modules/terminal-ui.md`.
- Surfaces → `guides/better-ui/GUIDE.md`. Accessibility and forms → `guides/better-accessibility/GUIDE.md`.
- Compare renders → `guides/visual-verify/GUIDE.md`. Use isolated profiles and never extract credentials.

## Pages and documents

- Charts, tables or dashboards → `modules/data-charts.md`.
- Landing → `modules/landing-page.md`. Report → `modules/report.md`. Slides → `modules/slide-deck.md`.
- When deciding evidence or composition, consult `modules/reader-and-evidence.md` or `modules/visual-system.md` respectively.

For shadcn/ui, view transitions, Expo animation, mobile-native details, gestures, stress cases, sound, a grid or website measurements use `TECH.md`.
