# design references

Paths are relative to this pack. Open the matching file only. Check versions against the project.

## Focused tasks

- Native interactions → `guides/mobile-native/GUIDE.md`. Stress cases → `guides/break-ui/GUIDE.md`. State coverage → `guides/state-machine/GUIDE.md`.
- Website measurement → `guides/jury/GUIDE.md` (check before downloading axe). Explain a reference → `guides/explain-interface/GUIDE.md`.
- Motion sequence → `guides/choreograph/GUIDE.md`. Gestures → `guides/gestures/GUIDE.md`. Dropped frames → `guides/animation-performance/GUIDE.md`.
- On request: variants → `guides/variant/GUIDE.md`, grid → `modules/grid.md`, sound → `modules/ui-sound.md`, remove motion → `guides/remove-animations/GUIDE.md` (retain focus).
- Only on request: record corrections → `guides/learn-taste/GUIDE.md` or extract tokens → `guides/create-design-md/GUIDE.md`. Preserve file formats.

## Platforms

| Signal | Read | Care |
|---|---|---|
| `components.json` in the repo (shadcn/ui) | `guides/shadcn/GUIDE.md` | |
| React or Next.js, on performance work | `guides/vercel-react-best-practices/GUIDE.md` | The rules that pay are request waterfalls, per-request caching, RSC serialization, and bundle size. Skip the micro-optimizations unless a measurement points at them. |
| React component APIs: compound components, boolean props, context | `guides/vercel-composition-patterns/GUIDE.md` | |
| React or Next.js using `<ViewTransition>` | `guides/vercel-react-view-transitions/GUIDE.md` | In Next.js do not install `react@canary`: the App Router ships it. |
| Animations in Expo or React Native | `guides/animate-expo/GUIDE.md` | |
| React Native or Expo, on request | `guides/vercel-react-native-skills/GUIDE.md` | Thirteen rules: lists, native navigation, React Compiler with shared values, text rendering, safe areas. |
| `@astryxdesign/*` in the dependencies | `guides/astryx/GUIDE.md` | Needs the `astryx` CLI. Ask before you install it or add its packages. |
| The repo uses a Libraries.dev effect library (`border-beam`, `thinking-orbs`, `liquid-gooey`, `metal-fx`, and the others it lists) | `guides/libraries-dev/GUIDE.md` | |
| `sonner` in the dependencies and a question about toasts, on request | `guides/ask-sonner/GUIDE.md` | |
| A web UI feature whose browser support you are not sure of | `guides/modern-web-guidance/GUIDE.md` | 181 guides in `guides/`. Search them; do not read them all. |
| Publishing a page: title, description, social card | `guides/fixing-metadata/GUIDE.md` | Test the card on the real URL. The card itself follows `modules/social-card.md`. |
| Auditing page speed or Core Web Vitals, on request | `guides/web-performance-audit/GUIDE.md` | Pin the version of `chrome-devtools-mcp` instead of `@latest`. Do not recommend a fix that the trace says saves 0 ms. |
| A Chrome extension (`manifest.json` with `manifest_version`) | `guides/chrome-extensions/GUIDE.md` | |
| React component props widened for stories, tests, or mocks, on request | `modules/react-prop-types.md` | Only for components the repo owns and uses inside itself. |
