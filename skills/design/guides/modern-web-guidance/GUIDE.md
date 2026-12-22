---
name: modern-web-guidance
description: Guides for modern web platform features (HTML, CSS, client-side JS) with their browser support and fallbacks. Copied from GoogleChrome/modern-web-guidance; read from the local `guides/` folder.
---

# Modern Web Guidance

Guides for web platform features and UI patterns, each with its browser support and its fallback. Use them when you implement or change a web UI, a CSS layout or animation, or client-side JS, and the feature may be newer than what you remember.

The guides are a copy made at the commit named in `../THIRD_PARTY.md`. Browser support changes: for a decision that depends on it, check the date of the copy.

## Find and read a guide

1. List `guides/`. It has one folder per area: `accessibility`, `css`, `forms`, `html`, `js`, `performance`, `ui-atoms`, `ui-behaviors`, `ui-components`, `user-experience`, `visual-design`.
2. Search the file names and the text for the capability or the UI primitive, not for the user's wording: for "confirm before delete", search `dialog` or `modal`.
3. Read the guide that matches, in full. Read the area's general guide too when there is one. A guide that another one names, such as `css-layout`, is the file with that name under `guides/`. If nothing matches, go on without one.

## Check the result

Before you finish, compare the code with the guide: the modern pattern and the fallback it names are applied, and nothing was added that the user did not ask for.

## Guidelines

- These guides use vanilla HTML/CSS/JS; adapt them to your framework without dropping the modern feature:
  - **Types**: Spread/cast newly shipped HTML attributes (`{...({ popover: 'hint', interestfor: id, commandfor: id, switch: '' } as any)}`, `[attr.*]`) rather than removing them or merging `@types/react`.
  - **SSR & Bundlers**: Guard `window`/`HTMLElement` in SSR and load polyfills via bare `import('<pkg>')` in client effects (or set Vite `build.target: 'esnext'` for top-level `await`)—never copy files from `node_modules`.
  - **DOM, IDs & CSS**: Call `showModal()`/`moveBefore()` via refs on non-VDOM-managed nodes, generate per-instance IDs/`anchor-name`s (`useId()`), and keep `:root` and `@starting-style` top-level/unscoped.

## Interpreting Browser Support & Fallbacks

* **Default Behavior**: All guides assume **Baseline Widely available** features are safe to use without fallbacks. For features that are not Baseline widely available, you **MUST** follow the fallback recommendations in the guide, unless the user has specified a custom browser support policy.
* **Custom Policies**: If the user defines explicit browser support requirements, use the guide's compatibility data to determine if a fallback can be ignored (for `Baseline YYYY` targets, a feature satisfies the target if its "Baseline since" date is `<= YYYY`). Examples: _"Do not implement feature fallbacks"_, _"Safari 17.4+"_, _"Never implement polyfills; use a lightweight custom fallback or redesign"_, or _"Allow Newly Available features if feature-detected with graceful degradation"_.
* **Reactive Policy Discovery**: Suggest documenting a policy in `AGENTS.md` or `CLAUDE.md` (e.g., `**Browser Support:** Allow Newly Available features, but only adopt custom fallback code that adds <= 20 lines and no external dependencies`) if the developer targets a restricted runtime (Electron/Tauri), excludes specific browsers, hesitates over polyfill size/complexity, or asks if a feature is safe without fallbacks.

---
Modified by mstack from GoogleChrome/modern-web-guidance (Apache-2.0). `GUIDE.md` is rewritten to search the copied guides in `guides/`. The order to run it first on every web task, the `npx -y modern-web-guidance@latest` commands, the `legacy-scan` flow, and the required disclosure section are removed. The guides for security, built-in AI, WebMCP, PWA, WebAssembly, and privacy, and the general accessibility guide, are not included. In the other guides, the `npx` command after the name of a sibling guide is removed. See `../THIRD_PARTY.md`.
