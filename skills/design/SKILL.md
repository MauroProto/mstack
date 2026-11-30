---
name: design
description: User interfaces and the web platform. For now it holds guides for one technology each: shadcn/ui, React and React Native performance and component patterns, view transitions, Expo animations, Sonner, Astryx, Libraries.dev effects, pretext, modern web platform APIs, page metadata, web performance audits, Chrome extensions, and isometric SVG figures. Use when the repo or the request names one of them.
---

# design

The general design modules of this pack are not written yet.

## Guides for one technology

Each folder under `guides/` is a skill that someone else wrote for one technology, copied at the commit named in `guides/THIRD_PARTY.md`. Read a guide only when its signal matches the repo or the request. "On request" means: open it when the user asks for that tool, not because the repo matches.

- A guide is a copy with a date. Before you rely on a claim about a version, check the version the repo has installed.
- A guide shows the commands of its tool: installs, `@latest` runners, deploys, pushes. They are reference. Install, deploy, commit, push, or start a subagent only when the user asked.

| Signal | Read | Care |
|---|---|---|
| React or Next.js, on performance work | `guides/vercel-react-best-practices/GUIDE.md` | The rules that pay are request waterfalls, per-request caching, RSC serialization, and bundle size. Skip the micro-optimizations unless a measurement points at them. |
| React component APIs: compound components, boolean props, context | `guides/vercel-composition-patterns/GUIDE.md` | |
| React or Next.js using `<ViewTransition>` | `guides/vercel-react-view-transitions/GUIDE.md` | In Next.js do not install `react@canary`: the App Router ships it. |
| React Native or Expo, on request | `guides/vercel-react-native-skills/GUIDE.md` | Several rules are basic. The ones on lists, native navigation, and React Compiler with shared values are the useful ones. |
| Animations in Expo or React Native | `guides/animate-expo/GUIDE.md` | |
| `components.json` in the repo (shadcn/ui) | `guides/shadcn/GUIDE.md` | |
| `sonner` in the dependencies | `guides/ask-sonner/GUIDE.md` | |
| `@astryxdesign/*` in the dependencies | `guides/astryx/GUIDE.md` | Needs the `astryx` CLI. Ask before installing it. |
| The repo uses a Libraries.dev effect library (`border-beam`, `thinking-orbs`, `liquid-gooey`, `metal-fx`, and the others it lists) | `guides/libraries-dev/GUIDE.md` | Its models are free for development and non-commercial use only. |
| React component props widened for stories, tests, or mocks | `guides/narrow-react-prop-types/GUIDE.md` | |
| `@chenglou/pretext` in the dependencies | `guides/pretext/GUIDE.md` | Written against version 0.0.6. The library moves fast. |
| A web UI feature whose browser support you are not sure of | `guides/modern-web-guidance/GUIDE.md` | 211 guides in `guides/`. Search them; do not read them all. |
| Publishing a page: title, description, social card | `guides/fixing-metadata/GUIDE.md` | Test the card on the real URL. |
| Auditing page speed or Core Web Vitals, on request | `guides/web-performance-audit/GUIDE.md` | Pin the version of `chrome-devtools-mcp` instead of `@latest`. Do not recommend a fix that the trace says saves 0 ms. |
| A Chrome extension (`manifest.json` with `manifest_version`) | `guides/chrome-extensions/GUIDE.md` | |
| An isometric SVG figure that explains a technical idea, on request | `guides/anatomy/GUIDE.md` | A kit with its own build scripts. |

## Not copied

These were reviewed and are worth using, but they cannot be copied here. Install them from their source.

- `next-best-practices`, from Vercel: no license in any published copy.
- `transitions-dev`, [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev): its license forbids republishing the collection.
- `stageshow`, [benjitaylor/skills](https://github.com/benjitaylor/skills): MIT, but it bundles app icons and brand artwork that the license does not cover.
- `react-doctor`, [millionco/react-doctor](https://github.com/millionco/react-doctor): MIT, but its CLI sends telemetry by default. Run it with `--no-telemetry` and a pinned version.
