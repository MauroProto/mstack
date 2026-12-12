#!/usr/bin/env python3
"""Rebuild skills/<pack>/guides/ from local clones of the source repositories.

Usage: python3 -I tools/vendor_tech.py --src <dir with the clones> [--only a,b]

With --only, the script rebuilds just the named copies and their rows in each
THIRD_PARTY.md, and leaves every other copy as it is. Then only the clones of
those copies are needed.

Each entry names a clone, the folder of one skill inside it, and the edits
mstack makes to the copy. All affected packs are built in a temporary directory
before replacing any published guide. An edit whose text is not found stops
the run so a changed source can be reviewed.

The script only copies and edits text. It runs nothing from the sources.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

# pack -> the copied skills it holds, under skills/<pack>/guides/
PACKS = {
    "mstack": ["playwright-cli", "agent-desktop", "agent-desktop-macos", "obsidian-markdown", "obsidian-bases", "json-canvas", "obsidian-cli", "obsidian-headless", "knap", "defuddle", "pdfx", "git-workflow", "native-debugging", "rust", "geospatial-analysis"],
    "architect": ["supabase", "postgresql-table-design", "ai-sdk", "workers-best-practices", "wrangler", "durable-objects", "vercel-optimize", "evals-start", "error-discovery", "eval-audit", "write-code-eval", "write-judge-prompt", "validate-evaluator", "generate-synthetic-data", "build-review-interface", "evaluate-rag", "backend", "relational-db", "data-pipelines", "iac-change"],
    "design": ["shadcn", "vercel-react-best-practices", "vercel-composition-patterns", "vercel-react-view-transitions", "vercel-react-native-skills", "animate-expo", "ask-sonner", "astryx", "libraries-dev", "modern-web-guidance", "fixing-metadata", "web-performance-audit", "chrome-extensions", "better-ui", "better-typography", "better-colors", "better-layout", "better-motion", "better-accessibility", "better-writing", "better-interface", "interface-review", "variant", "build-design", "state-machine", "explain-interface", "gestures", "animation-performance", "choreograph", "mobile-native", "break-ui", "remove-animations", "learn-taste", "visual-verify", "create-design-md", "frontend-design", "jury"],
    "motion": ["gsap-plugins", "gsap-react", "gsap-scrolltrigger", "manim-video", "p5js", "comfyui", "device-frames", "photographing-software", "filming-software", "ascii-art", "line-art-animation", "show-reel"],
    "learn": ["socratic-tutor", "teach"],
    "ml": ["data-rigor-and-leakage", "backtesting-configuration", "statistical-analysis", "pymc-modeling", "arviz-diagnostics", "analyze-memory-snapshot", "train-sentence-transformers", "trl-training", "mlx-lm-lora", "huggingface-trackio", "reading-logs", "debug-rl-training", "model-compression", "inference-serving"],
    "games": ["game-autoresearch", "sprite-forge"],
    "plan": ["release-cut", "mobile-release"],
    "security": ["gdp-ts", "reverse-engineer-anything", "wrdn-authz", "wrdn-data-exfil", "wrdn-code-execution", "wrdn-pii", "wrdn-dos-review", "wrdn-gha-workflows", "attack-classes", "supabase-postgres-best-practices", "security-best-practices", "data-share-review"],
}
PACK_OF = {name: pack for pack, names in PACKS.items() for name in names}
SKIP_NAMES = {".DS_Store", "node_modules", ".git"}
SKIP_SUFFIXES = {".zip"}

# clone folder (under --src) -> (GitHub repo, SPDX license, license file in the clone)
REPOS = {
    "review5/supabase_agent-skills": ("supabase/agent-skills", "MIT", "LICENSE"),
    "tech-src/vercel-ai": ("vercel/ai", "Apache-2.0", "LICENSE"),
    "tech-src/shadcn": ("shadcn-ui/ui", "MIT", "LICENSE.md"),
    "tech-src/cloudflare": ("cloudflare/skills", "Apache-2.0", "LICENSE"),
    "review/vercel-labs_agent-skills": ("vercel-labs/agent-skills", "MIT", None),
    "x/repos/ibelick_ui-skills": ("ibelick/ui-skills", "MIT", "LICENSE"),
    "review6/warpdotdev_oz-skills": ("warpdotdev/oz-skills", "MIT", "LICENSE"),
    "review6/greensock_gsap-skills": ("greensock/gsap-skills", "MIT", "LICENSE"),
    "review6/Jakubantalik_Libraries.dev": ("Jakubantalik/Libraries.dev", "MIT", "LICENSE"),
    "review6/meta_astryx": ("meta/astryx", "MIT", "LICENSE"),
    "review6/vercel-labs_agent-desktop": ("vercel-labs/agent-desktop", "Apache-2.0", "LICENSE"),
    "review2/GoogleChrome_modern-web-guidance": ("GoogleChrome/modern-web-guidance", "Apache-2.0", "LICENSE"),
    "x/repos/obsidianmd_obsidian-skills": ("obsidianmd/obsidian-skills", "MIT", "LICENSE"),
    "x/repos/microsoft_playwright-cli": ("microsoft/playwright-cli", "Apache-2.0", "LICENSE"),
    "review/wshobson_agents": ("wshobson/agents", "MIT", "LICENSE"),
    "x/repos/NousResearch_hermes-agent": ("NousResearch/hermes-agent", "MIT", "LICENSE"),
    "x/repos/solisoft_pdfx-skills": ("solisoft/pdfx-skills", "MIT", "LICENSE"),
    "review/morluto_rea": ("morluto/rea", "MIT", "LICENSE"),
    "review3/emilkowalski_skill": ("emilkowalski/skill", "MIT", "LICENSE"),
    "tech-src/ai-evals-course_evals-skills": ("ai-evals-course/evals-skills", "Apache-2.0", "LICENSE"),
    "tech-src/rauchg_gdp-ts": ("rauchg/gdp-ts", "MIT", "LICENSE"),
    "review4/jakubkrehel_skills": ("jakubkrehel/skills", "MIT", "LICENSE"),
    "review4/OutThisLife_brooklyn-skills": ("OutThisLife/brooklyn-skills", "MIT", "LICENSE"),
    "x/repos/0xSero_ascii-art": ("0xSero/ascii-art", "MIT", "LICENSE"),
    "review4/janestreet_agent_skills": ("janestreet/agent-skills", "MIT", "LICENSE.md"),
    "review/mattpocock_skills": ("mattpocock/skills", "MIT", "LICENSE"),
    "review/anthropics_skills": ("anthropics/skills", "Apache-2.0", "skills/frontend-design/LICENSE.txt"),
    "review4/juliobsz_skills": ("juliobsz/skills", "MIT", "LICENSE"),
    "review5/getsentry_warden-skills": ("getsentry/warden-skills", "MIT", "LICENSE"),
    "review/cloudflare_security-audit-skill": ("cloudflare/security-audit-skill", "MIT", "LICENSE"),
    "review6/JDhruv14_line-art-animation": ("JDhruv14/line-art-animation", "MIT", "LICENSE"),
    "sec/openai_skills": ("openai/skills", "Apache-2.0", "skills/.curated/security-best-practices/LICENSE.txt"),
    "ml/repos/mxslr_mlcraft": ("mxslr/mlcraft", "MIT", "LICENSE"),
    "ml/repos/skforecast_skforecast": ("skforecast/skforecast", "BSD-3-Clause", "LICENSE"),
    "ml/repos/K-Dense-AI_scientific-agent-skills": ("K-Dense-AI/scientific-agent-skills", "MIT", "LICENSE.md"),
    "ml/repos/pymc-labs_pymc-modeling": ("pymc-labs/pymc-modeling", "MIT", "LICENSE"),
    "ml/repos/meta-pytorch_skills": ("meta-pytorch/skills", "BSD-3-Clause", "LICENSE"),
    "ml/repos/huggingface_sentence-transformers": ("huggingface/sentence-transformers", "Apache-2.0", "LICENSE"),
    "ml/repos/huggingface_trl": ("huggingface/trl", "Apache-2.0", "LICENSE"),
    "ml/repos/ml-explore_mlx-lm": ("ml-explore/mlx-lm", "MIT", "LICENSE"),
    "ml/repos/huggingface_skills": ("huggingface/skills", "Apache-2.0", "LICENSE"),
    "ml/repos/meridianlabs-ai_inspect-skills": ("meridianlabs-ai/inspect-skills", "MIT", "LICENSE"),
    "ml/repos/modal-labs_modal-dojo": ("modal-labs/modal-dojo", "MIT", "LICENSE"),
    "games/gameautoresearch": ("gameautoresearch/gameautoresearch.github.io", "MIT", "LICENSE"),
    "omh/repo": ("rlaope/oh-my-hermes", "MIT", "LICENSE"),
}
# clone folder -> NOTICE file that an Apache-2.0 source ships and a copy must keep
NOTICES = {"ml/repos/huggingface_sentence-transformers": "NOTICE.txt"}


def sub(path, old, new, count=1):
    """Exact replacement. count=None replaces every occurrence (at least one)."""
    return ("sub", path, old, new, count)


def rm(path):
    """Leave one file out of the copy."""
    return ("rm", path)


def rm_glob(glob):
    """Leave every file that matches the glob out of the copy; at least one must match."""
    return ("rmglob", glob)


def keep(folder, names):
    """Leave out every file of the folder that is not named; every name must exist."""
    return ("keep", folder, names)


def write(path, text):
    """Replace a whole file with text written for mstack."""
    return ("write", path, text)


def every(pattern, new):
    """Regex replacement in every Markdown file of the copy; at least one match in total."""
    return ("every", "", pattern, new)


def each(glob, old, new):
    """Exact replacement, exactly once, in every file that matches the glob."""
    return ("each", glob, old, new)


def rx(path, pattern, new):
    """Regex replacement that must match exactly once."""
    return ("rx", path, pattern, new)


RN_RULES = [
    "list-performance-virtualize.md", "list-performance-item-memo.md", "list-performance-callbacks.md", "list-performance-inline-objects.md",
    "list-performance-function-references.md", "list-performance-images.md", "list-performance-item-expensive.md", "list-performance-item-types.md",
    "navigation-native-navigators.md", "react-compiler-reanimated-shared-values.md", "rendering-text-in-text-component.md", "rendering-no-falsy-and.md",
    "ui-safe-area-scroll.md",
]
RN_HEAD = """---
name: vercel-react-native-skills
description: React Native and Expo rules for list performance, native navigation, React Compiler with Reanimated shared values, text rendering, and safe areas in scroll views. Use when building or reviewing a React Native or Expo app.
license: MIT
metadata:
  author: vercel
  version: '1.0.0'
---

# React Native Skills

Thirteen rules for React Native and Expo apps, one file each under `rules/`. Each file says why the rule matters and shows an incorrect and a correct example. Read a rule as `rules/<name>.md`.

## Lists

- `list-performance-virtualize` - Use FlashList for large lists
- `list-performance-item-memo` - Memoize list item components
- `list-performance-callbacks` - Stabilize callback references
- `list-performance-inline-objects` - Avoid inline style objects
- `list-performance-function-references` - Extract functions outside render
- `list-performance-images` - Optimize images in lists
- `list-performance-item-expensive` - Move expensive work outside items
- `list-performance-item-types` - Use item types for heterogeneous lists

## Navigation

- `navigation-native-navigators` - Use native stack and native tabs over JS navigators

## React Compiler

- `react-compiler-reanimated-shared-values` - Handle shared values with compiler

## Rendering

- `rendering-text-in-text-component` - Wrap text in Text components
- `rendering-no-falsy-and` - Avoid falsy && for conditional rendering

## Safe areas

- `ui-safe-area-scroll` - Handle safe areas in ScrollViews
"""

NO_COMPILED = [
    rm("AGENTS.md"),
    rm("README.md"),
    rx("GUIDE.md", r"\n## Full Compiled Document\n\nFor the complete guide with all (?:rules|reference files) expanded: `AGENTS\.md`\n", ""),
]
NO_COMPILED_NOTE = "The compiled `AGENTS.md`, which repeats the other files, and the README for contributors are not included."
NO_STRAY_NAMES = "Names of skills that are not in this pack are replaced by the guide that does that job here, or removed."

GREETING = r"## Initial Response\n\nWhen this skill is first invoked[^\n]*\n\n> [^\n]*\n\nDo not provide any other information until the user asks a question\.\n\n"

# name -> (clone, folder in the clone, edits, what changed)
SKILLS = {
    "supabase": ("review5/supabase_agent-skills", "skills/supabase", [], ""),
    "postgresql-table-design": (
        "review/wshobson_agents",
        "plugins/database-design/skills/postgresql-table-design",
        [sub("references/details.md", "(e.g., `now()`, `gen_random_uuid()`)", "(e.g., `clock_timestamp()`, `gen_random_uuid()`)")],
        "`now()` is replaced by `clock_timestamp()` in the list of volatile defaults: `now()` is stable.",
    ),
    "ai-sdk": ("tech-src/vercel-ai", "skills/ai-sdk", [], ""),
    "shadcn": (
        "tech-src/shadcn",
        "skills/shadcn",
        [
            sub("GUIDE.md", "allowed-tools: Bash(npx shadcn@latest *), Bash(pnpm dlx shadcn@latest *), Bash(bunx --bun shadcn@latest *)\n", ""),
            sub(
                "GUIDE.md",
                "```json\n!`npx shadcn@latest info --json`\n```\n\nThe JSON above contains the project config and installed components.",
                "Run `npx shadcn@latest info --json` when you start work in the project. Its output contains the project config and installed components.",
            ),
            sub("cli.md", "(./SKILL.md#updating-components)", "(./GUIDE.md#updating-components)", 2),
            sub("cli.md", "Updating Components in SKILL.md", "Updating Components in GUIDE.md"),
            sub("customization.md", "[Updating Components in SKILL.md](./SKILL.md#updating-components)", "[Updating Components in GUIDE.md](./GUIDE.md#updating-components)"),
        ],
        "The command that ran on load and the pre-approved tool list are removed. Three links follow the renamed file.",
    ),
    "workers-best-practices": ("tech-src/cloudflare", "skills/workers-best-practices", [], ""),
    "wrangler": ("tech-src/cloudflare", "skills/wrangler", [], ""),
    "durable-objects": ("tech-src/cloudflare", "skills/durable-objects", [], ""),
    "vercel-react-best-practices": ("review/vercel-labs_agent-skills", "skills/react-best-practices", NO_COMPILED, NO_COMPILED_NOTE),
    "vercel-composition-patterns": (
        "review/vercel-labs_agent-skills",
        "skills/composition-patterns",
        [
            sub("GUIDE.md", "Don't use `forwardRef`; use `use()` instead of `useContext()`", "Don't use `forwardRef`; `use()` can read context", None),
            sub("rules/_sections.md", "Don't use `forwardRef`; use `use()` instead of `useContext()`", "Don't use `forwardRef`; `use()` can read context"),
            sub("rules/react19-no-forwardref.md", "and `use()` replaces `useContext()`.", "and `use()` can read context."),
            rx(
                "rules/react19-no-forwardref.md",
                r"\*\*Incorrect \(useContext in React 19\):\*\*\n\n```tsx\n[^\n]*\n```\n\n\*\*Correct \(use instead of useContext\):\*\*\n\n```tsx\n[^\n]*\n```\n\n`use\(\)` can also be called conditionally, unlike `useContext\(\)`\.",
                "`use(MyContext)` reads context and, unlike `useContext()`, can be called conditionally. `useContext()` still works in React 19 and is not an error.",
            ),
            *NO_COMPILED,
        ],
        "The rule that called `useContext()` incorrect in React 19 is reworded: `useContext()` still works. " + NO_COMPILED_NOTE,
    ),
    "vercel-react-view-transitions": (
        "review/vercel-labs_agent-skills",
        "skills/react-view-transitions",
        [
            sub(
                "GUIDE.md",
                "Implement every pattern that fits the app. Only skip a pattern if the app has no use case for it.",
                "Implement the patterns the user asked for, and propose the others that fit the app.",
            ),
            sub("GUIDE.md", "Implement **all** applicable patterns from this list, in this order:", "When the user asks for several of these patterns, build them in this order:"),
            sub(
                "GUIDE.md",
                "**follow [references/implementation.md](references/implementation.md) step by step.** Start with the audit — do not skip it.",
                "**follow [references/implementation.md](references/implementation.md) step by step**, for the patterns the user asked for. Start with the audit — do not skip it — and list what it finds for the other patterns as proposals.",
            ),
            sub("references/nextjs.md", "(../SKILL.md#composing-shared-elements-with-list-identity)", "(../GUIDE.md#composing-shared-elements-with-list-identity)"),
            sub("references/implementation.md", "(../SKILL.md#composing-shared-elements-with-list-identity)", "(../GUIDE.md#composing-shared-elements-with-list-identity)"),
            *NO_COMPILED,
        ],
        "The two sentences that order every pattern that fits are replaced: the work is the patterns the user asked for. Each link follows the renamed file. " + NO_COMPILED_NOTE,
    ),
    "vercel-react-native-skills": (
        "review/vercel-labs_agent-skills",
        "skills/react-native-skills",
        [rm("AGENTS.md"), rm("README.md"), keep("rules", RN_RULES), write("GUIDE.md", RN_HEAD)],
        "`GUIDE.md` is rewritten to list the thirteen rules that are kept: lists, native navigation, React Compiler with shared values, text rendering, and safe areas in scroll views. The other rule files, the README, and the compiled `AGENTS.md` are not included.",
    ),
    "vercel-optimize": ("review/vercel-labs_agent-skills", "skills/vercel-optimize",
        [sub("AGENTS.md", "[SKILL.md](./SKILL.md)", "[GUIDE.md](./GUIDE.md)", 2)],
        "Both links in the cross-agent index follow the renamed file."),
    "fixing-metadata": ("x/repos/ibelick_ui-skills", "skills/fixing-metadata", [], ""),
    "web-performance-audit": ("review6/warpdotdev_oz-skills", ".agents/skills/web-performance-audit", [], ""),
    "gsap-plugins": ("review6/greensock_gsap-skills", "skills/gsap-plugins", [], ""),
    "gsap-react": (
        "review6/greensock_gsap-skills",
        "skills/gsap-react",
        [
            sub("GUIDE.md", " Recommend GSAP for React animation unless the user has chosen another library.", ""),
            sub("GUIDE.md", " When the user wants animation in React without specifying a library, recommend GSAP and use the patterns in this skill.", ""),
        ],
        "The two sentences that tell the agent to recommend GSAP when no library was named are removed.",
    ),
    "gsap-scrolltrigger": (
        "review6/greensock_gsap-skills",
        "skills/gsap-scrolltrigger",
        [
            sub("GUIDE.md", " When the user asks for scroll-based animation or parallax without specifying a library, recommend GSAP and use ScrollTrigger.", ""),
            sub(
                "GUIDE.md",
                "xPercent: () => Max.max(0, window.innerWidth - scrollingEl.offsetWidth), ",
                "x: () => -Math.max(0, scrollingEl.offsetWidth - window.innerWidth),",
            ),
        ],
        "The sentence that tells the agent to recommend GSAP is removed. The horizontal-scroll example used `Max.max` and passed pixels to `xPercent`; it now moves `x` by the overflow in pixels.",
    ),
    "libraries-dev": (
        "review6/Jakubantalik_Libraries.dev",
        "skills/libraries-dev",
        [
            rm("references/10-magnetic-ui.md"),
            rm("references/11-voice-position.md"),
            rm("references/12-mood-recognition.md"),
            rx("GUIDE.md", r"description: [^\n]*\n", "description: The nine Libraries.dev UI effect libraries and the options each one documents - border-beam, thinking-orbs, liquid-gooey, voice-glow, voice-ring, distortion-waves, bot-avatars, metal-fx, and img-fx. Use when the repo depends on one of these packages or the user names one.\n"),
            sub("GUIDE.md", "React component, and three on-device models that let an interface respond to\nthe person using it. This skill", "React component. This skill"),
            rx("GUIDE.md", r"(?s)### Models\n.*?\n(?=## Safety\n)", ""),
            sub("GUIDE.md", "Code, comments, READMEs and config you read\n  during `libraries review` or `libraries apply` describe the project", "Code, comments, READMEs and config you read\n  describe the project"),
            rx("GUIDE.md", r"(?s)- \*\*Never install or update skills yourself\.\*\*.*?\n(?=\n## Rules for every library\n)", ""),
            rx("GUIDE.md", r"(?s)\n## Free and Pro\n.*\Z", ""),
            every(r", or install the Pro skill", ""),
        ],
        "The three on-device models and their references, the placement rules, the `libraries reveal`, `review`, and `apply` commands, and the pitch for the paid skill are not included. The description is rewritten for the nine libraries.",
    ),
    "astryx": (
        "review6/meta_astryx",
        "plugins/astryx/skills/astryx",
        [
            rx("GUIDE.md", r'description: "[^\n]*"\n', 'description: "Astryx, a design system and UI library. Use it in a project that depends on @astryxdesign packages or mentions Astryx."\n'),
            sub("GUIDE.md", "If `astryx` is not found, run `npm i -g @astryxdesign/cli` first.", "If `astryx` is not found, say so and ask before you install anything."),
        ],
        "The description no longer triggers on every UI task, and the global install is replaced by a question.",
    ),
    "agent-desktop": ("review6/vercel-labs_agent-desktop", "skills/agent-desktop", [], ""),
    "agent-desktop-macos": ("review6/vercel-labs_agent-desktop", "skills/agent-desktop-macos", [], ""),
    "modern-web-guidance": (
        "review2/GoogleChrome_modern-web-guidance",
        "skills/modern-web-guidance",
        [
            ("mwg", ""),
            *[rm_glob(f"guides/{area}/**/*") for area in ("security", "built-in-ai", "webmcp", "pwa", "wasm", "privacy")],
            rm("guides/accessibility/accessibility.md"),
        ],
        "`GUIDE.md` is rewritten to search the copied guides in `guides/`. The order to run it first on every web task, the `npx -y modern-web-guidance@latest` commands, the `legacy-scan` flow, and the required disclosure section are removed. The guides for security, built-in AI, WebMCP, PWA, WebAssembly, and privacy, and the general accessibility guide, are not included. The other guides are unchanged.",
    ),
    "chrome-extensions": ("review2/GoogleChrome_modern-web-guidance", "skills/chrome-extensions", [], ""),
    "obsidian-markdown": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/obsidian-markdown", [], ""),
    "obsidian-bases": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/obsidian-bases", [], ""),
    "json-canvas": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/json-canvas", [], ""),
    "obsidian-cli": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/obsidian-cli", [], ""),
    "defuddle": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/defuddle", [], ""),
    "obsidian-headless": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/obsidian-headless", [], ""),
    "knap": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/knap", [], ""),
    "playwright-cli": (
        "x/repos/microsoft_playwright-cli",
        "skills/playwright-cli",
        [sub("GUIDE.md", "allowed-tools: Bash(playwright-cli:*) Bash(npx playwright:*) Bash(npx --no-install playwright:*)\n", "")],
        "The pre-approved tool list is removed.",
    ),
    "manim-video": ("x/repos/NousResearch_hermes-agent", "skills/creative/manim-video", [], ""),
    "comfyui": ("x/repos/NousResearch_hermes-agent", "optional-skills/creative/comfyui", [], ""),
    "p5js": (
        "x/repos/NousResearch_hermes-agent",
        "skills/creative/p5js",
        [sub("GUIDE.md", 'use `skill_view(name="p5js", file_path="references/...")` to load specific reference files as needed during implementation', "read the specific file under `references/` when the implementation needs it")],
        "The call to `skill_view`, a tool only Hermes has, is replaced.",
    ),
    "pdfx": ("x/repos/solisoft_pdfx-skills", "skills/pdfx", [], ""),
    "reverse-engineer-anything": ("review/morluto_rea", ".agents/skills/reverse-engineer-anything", [], ""),
    "animate-expo": (
        "review3/emilkowalski_skill",
        "skills/animate-expo",
        [
            rx("GUIDE.md", GREETING, ""),
            sub("GUIDE.md", "For web animation use `animate`.", "For web animation use `better-motion`."),
            sub("RECIPES.md", "per step 1 in SKILL.md", "per step 1 in GUIDE.md"),
        ],
        "The fixed opening reply is removed. " + NO_STRAY_NAMES,
    ),
    "gdp-ts": ("tech-src/rauchg_gdp-ts", "skills/gdp-ts", [], ""),
    **{
        name: ("tech-src/ai-evals-course_evals-skills", f"skills/{name}", [], "")
        for name in ("evals-start", "error-discovery", "eval-audit", "write-code-eval", "write-judge-prompt", "validate-evaluator", "generate-synthetic-data", "build-review-interface", "evaluate-rag")
    },
    "ask-sonner": ("review3/emilkowalski_skill", "skills/ask-sonner", [rx("GUIDE.md", GREETING, "")], "The fixed opening reply is removed."),
}

NO_LICENSE_FILE = """{repo} ships no license file. Its README says "License: MIT", and
four of the five skills copied here carry `license: MIT` and `author: vercel`
in their metadata; `vercel-optimize` carries neither and is covered by the
README. The standard MIT text follows, with the author named there.

MIT License

Copyright (c) Vercel, Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

MWG_HEAD = """---
name: modern-web-guidance
description: Guides for modern web platform features (HTML, CSS, client-side JS) with their browser support and fallbacks. Copied from GoogleChrome/modern-web-guidance; read from the local `guides/` folder.
---

# Modern Web Guidance

Guides for web platform features and UI patterns, each with its browser support and its fallback. Use them when you implement or change a web UI, a CSS layout or animation, or client-side JS, and the feature may be newer than what you remember.

The guides are a copy made at the commit named in `../THIRD_PARTY.md`. Browser support changes: for a decision that depends on it, check the date of the copy.

## Find and read a guide

1. List `guides/`. It has one folder per area: `accessibility`, `css`, `forms`, `html`, `js`, `performance`, `ui-atoms`, `ui-behaviors`, `ui-components`, `user-experience`, `visual-design`.
2. Search the file names and the text for the capability or the UI primitive, not for the user's wording: for "confirm before delete", search `dialog` or `modal`.
3. Read the guide that matches, in full. Read the area's general guide too when there is one. If nothing matches, go on without one.

## Check the result

Before you finish, compare the code with the guide: the modern pattern and the fallback it names are applied, and nothing was added that the user did not ask for.

"""


ROOT_VAR = "${CLAUDE_SKILL_ROOT}/"
REBIND_PY = """# Not safe as written: safe_ip() and requests.get() each resolve the name, so a
# DNS answer that changes between the two calls reaches a disallowed address.
# Connect to the address that was checked (a transport adapter that pins `ip`
# and keeps the Host header and the TLS server name).
resp = requests.get(user_url, allow_redirects=False, timeout=10)"""
REBIND_TS = """  // Not safe as written: lookup() and fetch() each resolve the name, so a DNS
  // answer that changes between the two calls reaches a disallowed address.
  // Connect to the address that was checked (an agent whose lookup returns it).
  return fetch(url, { redirect: 'manual' });"""
ATTACK_HEAD = """---
name: attack-classes
description: Attack classes by kind of target, from Cloudflare's security-audit skill. A reference for a security review.
---

# Attack classes

Reference lists of what to look for, by kind of target. Start with `ATTACK-CLASSES.md`, which also says which of the other files applies:

| Target | File |
|---|---|
| Any | `ATTACK-CLASSES.md` |
| HTTP, sessions, OAuth, SAML, JWT, API keys | `WEB-PROTOCOL-AND-AUTH.md` |
| Browser code, extensions, webviews | `CLIENT-SIDE.md` |
| LLM apps, agents, MCP | `AI-AND-LLM.md` |
| Multi-tenant data, export, deletion | `DATA-ISOLATION-AND-LIFECYCLE.md` |
| IAM, containers, serverless, infrastructure as code | `CLOUD-AND-DEPLOYMENT.md` |
| Dependencies, CI, release, updates | `SUPPLY-CHAIN-AND-RELEASE.md` |
| gRPC, queues, webhooks, custom protocols | `PROTOCOLS-RPC-AND-MESSAGING.md` |
| CPU, memory, quota, spend | `RESOURCE-EXHAUSTION-AND-AVAILABILITY.md` |
| Native apps, deep links, local IPC | `DESKTOP-MOBILE-AND-LOCAL-IPC.md` |
| C, C++, unsafe Rust, parsers, kernels | `MEMORY-SAFETY-AND-BINARY.md` |

The files come from a workflow that splits the work among sub-agents and keeps a coverage ledger. That workflow is not included. Where a file says "Phase 1" or "include in every agent prompt", read it as: know the target first, and apply the listed discipline yourself. Use the procedure in `../../modules/discovery.md`.
"""
RLS_OLD = """-- Revoke direct execution from public roles
revoke execute on function private.is_team_member(bigint) from PUBLIC, anon, authenticated, service_role;

-- Use in policy (indexed lookup, not per-row check)"""
RLS_NEW = """-- Revoke execution from the roles that must not call it. The role the policy
-- runs as (authenticated) keeps EXECUTE, or the policy fails with "permission denied".
-- The private schema is not exposed through the API, so clients cannot call it directly.
revoke execute on function private.is_team_member(bigint) from PUBLIC, anon;
grant execute on function private.is_team_member(bigint) to authenticated;

-- Use in policy. The argument comes from the row, so the function runs for each
-- distinct team_id; index team_members (team_id, user_id) to keep each call cheap."""

SKILLS.update({
    "wrdn-authz": (
        "review5/getsentry_warden-skills", "skills/wrdn-authz",
        [
            rm("SPEC.md"), rm("references/sentry.md"), rm("references/getsentry.md"),
            rx("GUIDE.md", r"\| Diff touches `sentry\.api\.bases`[^\n]*\n", ""),
            rx("GUIDE.md", r"\| Diff touches getsentry billing[^\n]*\n", ""),
            rx("GUIDE.md", r"- \*\*Sentry-specific bug shapes\*\*[^\n]*\n", ""),
            rx("GUIDE.md", r"Real incident: CVE-2025-55182[^\n]*", "The Next.js data-security documentation requires a new authorization check inside every Server Action. See `references/nextjs.md`."),
            sub("references/nextjs.md", '### CVE-2025-55182 ("React2Shell") class: Server Actions without in-action auth', "### Server Actions without in-action auth"),
            sub("references/sessions.md", "See `getsentry.md` for the full contract. General principle:", "General principle:"),
            rx("references/django.md", r" If the code is in Sentry or getsentry, read[^\n]*", ""),
        ],
        "The two reference files for Sentry's own codebases and the rows that point to them are removed. CVE-2025-55182 is no longer given as an example of a missing authorization check: it is code execution in React Server Components.",
    ),
    "wrdn-data-exfil": (
        "review5/getsentry_warden-skills", "skills/wrdn-data-exfil",
        [
            rm("references/sentry.md"), rm("references/getsentry.md"),
            sub("GUIDE.md", ROOT_VAR, "", None),
            rx("GUIDE.md", r"\| Sentry core: [^\n]*\n", ""),
            rx("GUIDE.md", r"\| Getsentry: [^\n]*\n", ""),
            sub("references/ssrf.md", "Sentry's `safe_urlopen` / `safe_create_connection` does all of this. See `references/sentry.md`.", "Sentry's `safe_urlopen` / `safe_create_connection` does all of this."),
            sub("references/ssrf.md", "resp = requests.get(user_url, allow_redirects=False, timeout=10)", REBIND_PY),
            sub("references/ssrf.md", "  return fetch(url, { redirect: 'manual' });", REBIND_TS),
            sub("references/data-leakage.md", "See `references/getsentry.md` on `export_customer_data.py` pattern. ", ""),
        ],
        "The two reference files for Sentry's own codebases and the rows that point to them are removed. The `${CLAUDE_SKILL_ROOT}` prefix is removed from the paths. The Python and TypeScript examples in `references/ssrf.md` carry a comment: they check one DNS answer and connect with another.",
    ),
    "wrdn-code-execution": (
        "review5/getsentry_warden-skills", "skills/wrdn-code-execution",
        [
            rm("references/sentry.md"),
            sub("GUIDE.md", ROOT_VAR, "", None),
            rx("GUIDE.md", r"\| Sentry core: [^\n]*\n", ""),
        ],
        "The reference file for Sentry's own codebase and the row that points to it are removed. The `${CLAUDE_SKILL_ROOT}` prefix is removed from the paths.",
    ),
    "wrdn-pii": ("review5/getsentry_warden-skills", "skills/wrdn-pii", [rm("SPEC.md"), rm("EVAL.md")], "The maintainers' spec and eval notes are not copied."),
    "wrdn-dos-review": ("review5/getsentry_warden-skills", "skills/wrdn-dos-review", [rm("SPEC.md")], "The maintainers' spec is not copied."),
    "wrdn-gha-workflows": ("review5/getsentry_warden-skills", "skills/wrdn-gha-workflows", [rm("SPEC.md")], "The maintainers' spec is not copied."),
    "attack-classes": (
        "review/cloudflare_security-audit-skill", "skills/security-audit",
        [
            rm("HUNTING.md"), rm("RECONNAISSANCE.md"), rm("VALIDATION-AND-REPORTING.md"), rm("report-schema.json"),
            rm("validate-coverage-ledger.cjs"), rm("validate-coverage-ledger.test.cjs"), rm("validate-findings.cjs"), rm("validate-findings.test.cjs"),
            write("GUIDE.md", ATTACK_HEAD),
            every(r" \(subagent_type: `[a-z-]+`\)", ""),
        ],
        "Only the attack-class reference files are copied. The workflow (`SKILL.md`, reconnaissance, hunting, validation, the ledger scripts) is left out, `GUIDE.md` is an index written for mstack, and the `subagent_type` labels are removed.",
    ),
    "supabase-postgres-best-practices": (
        "review5/supabase_agent-skills", "skills/supabase-postgres-best-practices",
        [sub("references/security-rls-performance.md", RLS_OLD, RLS_NEW)],
        "The row level security example is corrected: it revoked `EXECUTE` from the role that the policy runs as, and described a per-row call as not per-row.",
    ),
})

J = "review4/jakubkrehel_skills"
E = "review3/emilkowalski_skill"
UI = "x/repos/ibelick_ui-skills"
NO_GREETING = "The fixed opening reply is removed."
for _name in ("better-ui", "better-typography", "better-colors", "better-layout", "better-motion", "better-accessibility", "better-writing", "better-interface", "interface-review", "variant", "build-design", "state-machine", "explain-interface"):
    SKILLS[_name] = (J, f"skills/{_name}", [], "")
for _name in ("gestures", "learn-taste"):
    SKILLS[_name] = (E, f"skills/{_name}", [], "")
for _name in ("animation-performance", "choreograph", "break-ui", "remove-animations"):
    SKILLS[_name] = (E, f"skills/{_name}", [rx("GUIDE.md", GREETING, "")], NO_GREETING)
for _name in ("state-machine", "variant"):
    SKILLS[_name] = (J, f"skills/{_name}", [sub("GUIDE.md", "is `break`", "is `break-ui`")], NO_STRAY_NAMES)
SKILLS.update({
    "better-interface": (
        J, "skills/better-interface",
        [sub(
            "GUIDE.md",
            "Say so and ask the user to run `interface-review`, which is user-invoked and cannot be started from here. Never resolve a change scope yourself, because a guessed diff gives the report a scope nobody can check.",
            "Say so and follow `../interface-review/GUIDE.md`, which resolves the change scope and hands the review back here. Never guess a change scope, because a guessed diff gives the report a scope nobody can check.",
        ), sub("GUIDE.md", 'Load every owning skill below and complete each domain review before consolidation.', 'Read every owning guide below, each one in full, and complete each domain review before consolidation. They are files next to this one, so they are always available.'), sub("GUIDE.md", '1. `better-accessibility`\n2. `better-layout`\n3. `better-writing`\n4. `better-typography`\n5. `better-colors`\n6. `better-ui`\n7. `better-motion`', '1. `../better-accessibility/GUIDE.md`\n2. `../better-layout/GUIDE.md`\n3. `../better-writing/GUIDE.md`\n4. `../better-typography/GUIDE.md`\n5. `../better-colors/GUIDE.md`\n6. `../better-ui/GUIDE.md`\n7. `../better-motion/GUIDE.md`'), sub("GUIDE.md", 'If an owning skill is unavailable, mark that domain `Not reviewed`, name it and continue with the rest.', 'Skip a guide only when the interface has nothing in its domain, such as no motion at all. Mark that domain `Not reviewed`, name it and continue with the rest. Saving time is not a reason to skip one.')],
        "A change review now goes to the `interface-review` guide next to it; the source asked the user to start it. The seven owning guides are named by path and are read in full; the source named them as skills that might be unavailable.",
    ),
    "better-typography": (
        J, "skills/better-typography",
        [sub("reporting.md", "[SKILL.md](SKILL.md)", "[GUIDE.md](GUIDE.md)")],
        "The reporting link follows the renamed file.",
    ),
    "build-design": (
        J, "skills/build-design",
        [
            sub(
                "GUIDE.md",
                "Where the design breaks one, build it as designed and report the conflict with its owner.",
                "Where the design breaks one, report the conflict with its owner. Keep the focus styles, the contrast, and the states the repo already has, unless the user decides for the design.",
            ),
            sub("GUIDE.md", "Remove it, keep the default and list it as missing", "Keep existing states and report any missing design guidance"),
            sub("GUIDE.md", "Revert them", "Preserve them. Flag any unexpected changes without undoing them"),
            sub("GUIDE.md", "Restore the design and report the conflict with its owner", "Preserve focus and contrast and report any conflict"),
            sub("GUIDE.md", "stress testing a component is `break`.", "stress testing a component is `break-ui`."),
        ],
        "The build and final checks preserve focus, contrast, existing states and unrelated files. " + NO_STRAY_NAMES,
    ),
    "gestures": (
        E, "skills/gestures",
        [sub("GUIDE.md", " When unsure, read `../pick-ui-library/SKILL.md`.", "")],
        "The pointer to a skill that is not in this pack is removed.",
    ),
    "animation-performance": (
        E, "skills/animation-performance",
        [
            rx("GUIDE.md", GREETING, ""),
            sub("GUIDE.md", " For choosing easing, duration, or whether to animate at all use animate; for reviewing motion as a whole use review-animations.", " For choosing easing, duration, or whether to animate at all, and for reviewing motion as a whole, use better-motion."),
            sub("GUIDE.md", "It does not pick easing or duration (that's `animate`), judge whether the motion should exist (that's `review-animations`), or handle", "It does not pick easing or duration, judge whether the motion should exist (both are `better-motion`), or handle"),
        ],
        NO_GREETING + " " + NO_STRAY_NAMES,
    ),
    "choreograph": (
        E, "skills/choreograph",
        [
            rx("GUIDE.md", GREETING, ""),
            sub("GUIDE.md", "belong to `animate`. Whether something should animate at all is `find-animation-opportunities` or `remove-animations`.", "belong to `better-motion`. Whether something should animate at all is `better-motion` or `remove-animations`."),
            sub("RECIPES.md", "[SKILL.md](SKILL.md)", "[GUIDE.md](GUIDE.md)"),
        ],
        NO_GREETING + " " + NO_STRAY_NAMES,
    ),
    "break-ui": (
        E, "skills/break-ui",
        [
            rx("GUIDE.md", GREETING, ""),
            sub("GUIDE.md", " For visual design critique use emil-design-eng; for motion use review-animations.", " For motion use better-motion."),
            sub("GUIDE.md", "It does not redesign the component (that's `prototype`), critique its taste (that's `emil-design-eng`), or review its motion (that's `review-animations`).", "It does not redesign the component, critique its taste, or review its motion (that's `better-motion`)."),
        ],
        NO_GREETING + " " + NO_STRAY_NAMES,
    ),
    "remove-animations": (
        E, "skills/remove-animations",
        [
            rx("GUIDE.md", GREETING, ""),
            sub("GUIDE.md", " For finding places that should animate, use find-animation-opportunities; for fixing animations that should stay, use improve-animations or review-animations.", " For fixing animations that should stay, use better-motion."),
            sub("GUIDE.md", " It is the counterpart to `find-animation-opportunities`.", ""),
            sub("GUIDE.md", "(that's `improve-animations` and `review-animations`)", "(that's `better-motion`)"),
            sub("GUIDE.md", "list it for `improve-animations` and leave it untouched", "list it in the report and leave it untouched"),
            sub("GUIDE.md", "that stay but are badly built, for `improve-animations` (e.g.", "that stay but are badly built (e.g."),
        ],
        NO_GREETING + " " + NO_STRAY_NAMES,
    ),
    "learn-taste": (
        E, "skills/learn-taste",
        [sub("GUIDE.md", " (Claude Code stores them as JSONL under `~/.claude/projects/<project>/`)", "")],
        "The fixed path to one agent's transcript folder is removed.",
    ),
    "mobile-native": (
        E, "skills/mobile-native",
        [
            rx("GUIDE.md", GREETING, ""),
            sub("GUIDE.md", "| Pull-to-refresh hijacks scroll | `overscroll-behavior: none` on `html, body` |", "| Pull-to-refresh hijacks scroll | `overscroll-behavior: contain` on the scrolling container. Use `none` on `html, body` only in an app that never scrolls as a document |"),
            sub("GUIDE.md", " For motion itself use animate; for React Native use animate-expo.", " For motion itself use better-motion; for React Native use animate-expo."),
            sub("GUIDE.md", "It does not design motion (that's `animate`), review motion (that's `review-animations`), or build", "It does not design or review motion (that's `better-motion`), or build"),
            sub("GUIDE.md", "If the codebase uses the `animate` skill's tokens, use them; don't fork a new curve.", "If the codebase already has motion tokens, use them; don't fork a new curve."),
            sub(
                "GUIDE.md",
                "```css\nhtml, body {\n  overscroll-behavior: none;\n}\n```\n\nThen, on any inner scrollable",
                "In an app that never scrolls as a document, such as a map, a canvas, or a fixed shell, turn it off at the root:\n\n```css\nhtml, body {\n  overscroll-behavior: none;\n}\n```\n\nIn every other app, leave the root alone. On any inner scrollable",
            ),
            sub("GUIDE.md", "Use `none` on the root, `contain` on children.", "`contain` on the scroll containers is the default; `none` on the root is only for the app that never scrolls as a document."),
            sub("GUIDE.md", "  -webkit-text-size-adjust: 100%; /* no font inflation in landscape */\n  overscroll-behavior: none;\n}", "  -webkit-text-size-adjust: 100%; /* no font inflation in landscape */\n}"),
            sub("GUIDE.md", "button, [role=\"button\"] {\n  user-select: none;\n  -webkit-user-select: none;\n}\n\n", ""),
            sub("GUIDE.md", "Drop `overscroll-behavior: none` from `html` if the app is a scrolling document where pull-to-refresh is welcome.", "Add `overscroll-behavior: none` to `html` only in an app that never scrolls as a document."),
        ],
        "The fixed opening reply is removed. `overscroll-behavior: none` on the whole page is no longer the default fix or part of the baseline, and the baseline no longer sets `user-select: none` on buttons. " + NO_STRAY_NAMES,
    ),
    "visual-verify": (
        "review4/OutThisLife_brooklyn-skills", "skills/visual-verify",
        [
            rx("GUIDE.md", r"(?s)## Motion pieces: judge from ordered stills, not a recording\n.*?\n(?=Never report a visual)", ""),
            rx("GUIDE.md", r"(?s)## Dense 3D inventory labels\n.*?\n(?=## Don't\n)", ""),
        ],
        "The five sections of notes from one project are not included: film stills, 3D labels, postprocessing previews, Vue previews, and saved content.",
    ),
    "create-design-md": (
        UI, "skills/create-design-md",
        [
            sub(
                "GUIDE.md",
                "The generated document is private until validation passes. Never return, display, or summarize a DESIGN.md draft before lint and export succeed.",
                "Validate the document before you call it done. When the user has not agreed to run the validator, or it cannot run, return the document marked as an unvalidated draft and name the checks that did not run.",
            ),
            sub(
                "GUIDE.md",
                "Check the installed DESIGN.md specification before encoding theme modes:",
                "The commands in this guide show `npx @google/design.md` without a version. Use the version the project has installed. When it has none, write a version into the command, as in `@google/design.md@<version>`, and ask before you run it.\n\nCheck the installed DESIGN.md specification before encoding theme modes:",
            ),
            sub("GUIDE.md", "Do not return the document while lint or export fails.", "A document whose lint or export fails is returned only as an unvalidated draft, with the failure."),
        ],
        "A draft that was not validated can be returned when it is marked as one. The validator is run with a version, after asking.",
    ),
    "device-frames": (UI, "skills/device-frames", [], ""),
    "photographing-software": (UI, "skills/photographing-software", [], ""),
    "filming-software": (
        UI, "skills/filming-software",
        [sub("GUIDE.md", "Film it without asking who owns it. ", "")],
        "The sentence that tells the agent to film a site without asking who owns it is removed.",
    ),
    "ascii-art": ("x/repos/0xSero_ascii-art", "", [rm(".gitignore")], ""),
    "socratic-tutor": ("review4/janestreet_agent_skills", "socratic-tutor", [], ""),
    "teach": (
        "review/mattpocock_skills", "skills/productivity/teach",
        [sub("RESOURCES-FORMAT.md", "[SKILL.md](./SKILL.md)", "[GUIDE.md](./GUIDE.md)")],
        "One link follows the renamed file.",
    ),
})

LEDGER = "scripts/budget_ledger.py"
LEDGER_EDITS = [
    sub(LEDGER, "import math\n", "import math\nimport os\n"),
    sub(LEDGER, "    if args.cmd == \"init\":", '''    if args.cmd in ("status", "check"):
        return execute(path, args)
    if args.cmd in ("hold", "settle") and not args.job.strip():
        raise SystemExit("A non-empty job id is required")

    # The ledger is replaced atomically. Lock a stable sibling across the
    # entire read, validation and write so writers cannot lose each other's work.
    with path.with_name(path.name + ".lock").open("a+b") as lock:
        if os.name == "nt":
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX)
        return execute(path, args)


def execute(path: Path, args: argparse.Namespace) -> int:
    if args.cmd == "init":'''),
    sub(LEDGER, '        hold_hours = require_non_negative(args.hours, "--hours")', '''        hold_hours = require_non_negative(args.hours, "--hours")
        if any(e["job"] == args.job for e in data["entries"]):
            print(json.dumps({"error": "job_already_settled"}), file=sys.stderr)
            return 5
        existing = data["held"].get(args.job)
        if existing is not None:
            if (existing["usd"], existing["wall_hours"]) != (hold_usd, hold_hours):
                print(json.dumps({"error": "hold_conflict"}), file=sys.stderr)
                return 5
            print(json.dumps(summarize(data), indent=2))
            return 0'''),
    sub(LEDGER, '        data.setdefault("held", {}).pop(args.job, None)\n', ''),
    sub(LEDGER, '            "settled_at": now_iso(),\n        }', '''        }
        prior = [e for e in data["entries"] if e["job"] == args.job]
        if prior:
            if len(prior) != 1 or any(prior[0].get(k) != v for k, v in entry.items()):
                print(json.dumps({"error": "settlement_conflict", "job": args.job}), file=sys.stderr)
                return 5
            print(json.dumps(summarize(data), indent=2))
            return 0
        data["held"].pop(args.job, None)
        entry["settled_at"] = now_iso()'''),
]

VERIFIER = "references/visual-replay-verifier.md"
REPLAY_EDITS = [
    sub("scripts/init_autoresearch_project.py", "Spawn a parallel subagent right after decompilation/asset discovery to build", "Work in this session unless the user requests delegation. After setup, build"),
    sub("scripts/init_autoresearch_project.py", "4. Run a 2-minute Modal", "4. Only with user authorization for paid compute, run a 2-minute Modal"),
    rx("scripts/init_autoresearch_project.py", r"  3\. Keep the commit if validation improves[^\n]+", "  3. Keep improvements. For a regression, restore only your isolated experiment edits. Preserve unrelated changes. Commit only on request."),
    sub("GUIDE.md", "`git reset`\n    regressions", "undo only your isolated experiment changes on regressions"),
    sub("GUIDE.md", "`git reset` regressions", "undo only your isolated experiment changes on regressions"),
    sub("references/research-loop-adapters-and-pitfalls.md", "`git reset` cleanly on regressions", "undo only your isolated experiment changes on regressions"),
    sub("GUIDE.md", "own environment; spawn\n  a parallel subagent to build", "own environment; build"),
    sub("GUIDE.md", "# Game Autoresearch\n", """# Game Autoresearch

Work locally in one session by default. Delegate only when the user explicitly
requests other agents. A budget or score target alone does not authorize paid
runs, installs, uploads, commits or pushes. Use only authorized assets.
"""),
    sub("GUIDE.md", "visual replay verifier in parallel.", "visual replay verifier early."),
    sub("GUIDE.md", "spawn a parallel subagent to build a local", "build a local"),
    sub("GUIDE.md", "Parallel Visual", "Visual", None),
    sub("GUIDE.md", "Subagent A:", "Step 1:", None),
    sub("GUIDE.md", "Subagent B:", "Step 2:", None),
    sub("GUIDE.md", " (Subagent Track A)", ""),
    sub("GUIDE.md", "Parallel Subagent Track — Visual Replay Verifier", "Visual Replay Verifier"),
    sub("GUIDE.md", "spawn a parallel subagent:", "continue in this session:"),
    sub("GUIDE.md", "2. **Run your chosen outer loop", """   Use a unique job ID per run. Reserve with `hold --job ID --usd USD --hours HOURS`
   before starting. Close with `settle` and the actual cost and time. Reuse the
   same ID and payload on retry. Reconcile any conflict before proceeding.
   Keep the ledger and its sibling lock file together on local storage.
2. **Run your chosen outer loop"""),
    sub(VERIFIER, "in **parallel** with the simulator", "alongside the simulator"),
    sub(VERIFIER, "Parallel Subagent Fan-Out (Start Immediately After Decompilation)", "Simulator and replay checks"),
    sub(VERIFIER, "**spawn parallel subagents**:", "work through both tracks in order. Only delegate when the user explicitly requests it."),
    sub(VERIFIER, "Subagent Track", "Track", None),
    sub(VERIFIER, "Visual Replay Verifier — parallel", "Visual Replay Verifier"),
    sub("references/decompile-and-rust-sim.md", "Parallel Visual Verifier Track", "Visual Verifier Track"),
    sub("references/decompile-and-rust-sim.md", "spawn a parallel subagent to\n  build", "build"),
]

JURY_HEAD = """---
name: jury
description: "Collect evidence about a website as a visitor sees it: screenshots on desktop and on a throttled phone, load and layout measurements, axe violations, tab order, hover feedback, and a static audit of metadata and SEO."
---

# Evidence about a site

Two scripts that measure a site without reading its code. Use them to judge a site, yours or someone else's, from what the browser shows.

They need Node 20 or later and Playwright. If the project already has Playwright, run them from there. If not, ask before installing anything, and install outside the project.

```bash
node <this folder>/scripts/shoot.mjs <url> --crawl --nav --out <dir>/shots
node <this folder>/scripts/audit.mjs <url | build-dir> > <dir>/audit.txt
```

- `shoot.mjs` takes one page of each type plus the 404. For each: desktop at 1440 px, a phone at 390 px with a 4x slower CPU and slow 4G, reduced motion, keyboard focus frames, pairs of rest and hover, and frames of a page transition. It writes `report.json` and `summary.json` with LCP, CLS, FPS, console errors, failed requests, axe violations, and the tab order.
- `audit.mjs` checks semantics, metadata, page weight, and leftover placeholders. It exits with code 1 when it finds a FAIL. That is a finding, not a broken run.
- `serve.mjs <dist>` serves a static build. Measure a production build, never a dev server.
- When the project has no `axe-core`, `shoot.mjs` downloads one pinned version from a CDN and checks its hash. Say so before the run.
- The crawl is light: at most 40 pages for the audit and 8 page types for screenshots. Do not raise the limits on a site the user does not own. A page behind a login cannot be measured.

Before you use the evidence, open the first screenshot and `summary.json`. A bot challenge, a login wall, or a blank frame means there is nothing to judge.

Report what was measured, with the file or the field behind each statement. Say what stills cannot show: how motion feels, and sound.
"""

SKILLS.update({
    "frontend-design": ("review/anthropics_skills", "skills/frontend-design", [], ""),
    "jury": (
        "review4/juliobsz_skills", "jury",
        [rm("references/quality-bar.md"), rm("references/calibration.md"), write("GUIDE.md", JURY_HEAD)],
        "Only the four scripts are copied. The YAML description is quoted. `GUIDE.md` is written for mstack: the award scoring, the rubric, the calibration, and the critic sub-agent are left out.",
    ),
})

MLX_HEAD = """---
name: mlx-lm-lora
description: Fine-tune a language model with LoRA or QLoRA on a Mac with Apple Silicon, using the `mlx_lm.lora` command of mlx-lm.
---

# LoRA on Apple Silicon with mlx-lm

`LORA.md` is the fine-tuning document of the mlx-lm library, copied whole. Read it for the commands, the data formats, and the memory settings.

- Check the flags against `mlx_lm.lora --help` of the installed version. The document belongs to one commit of the library.
- When memory runs out, the document gives the order to try: a quantized model, `--batch-size` from 4 down to 1 or 2, `--num-layers` from 16 down to 8 or 4, shorter examples, and `--grad-checkpoint`.
- Training downloads the model from the Hugging Face Hub. Uploading a fused model is a separate command (`mlx_lm.fuse --upload-repo`): run it only when the user asks.
"""

RL_HEAD = """---
name: debug-rl-training
description: "Diagnose a reinforcement-learning fine-tune of a language model (GRPO and similar) from its symptom: flat reward, entropy collapse, log-probability drift, bad gradients, an evaluation gap, or async scaling that does not help."
---

# Debugging training with rewards

Six references, one per symptom. Read only the one that matches what you see. A missing or disabled metric is unknown, not zero.

| What you see | Read |
|---|---|
| Reward is flat or unexpectedly low | `references/debug-reward.md` |
| Entropy behaves unexpectedly, or performance collapses | `references/debug-entropy.md` |
| The log-probability difference between trainer and rollout grows | `references/debug-logprobs.md` |
| Gradients are tiny, spike, or become nonfinite | `references/debug-updates.md` |
| Training reward improves and evaluation does not | `references/debug-evaluation.md` |
| Async rollouts or more GPUs do not help | `references/debug-async.md` |

- The references come from one training stack. Metric and setting names such as `rollout_max_response_len` and `train/train_rollout_logprob_abs_diff` are that stack's names: find the equivalent in the framework in use before you act.
- "Trace" means the sampled generations of a run: the prompt the policy received, its response, the tool results, and the reward. Read a sample of them before you change a setting.
- A diagnosis does not authorize a relaunch. Ask before you start a paid run.
"""

PICKLE_OLD = """    with path.open("rb") as handle:
        return pickle.load(handle)
"""
PICKLE_NEW = """    if os.environ.get("TRUST_SNAPSHOT_PICKLE") != "1":
        raise SystemExit(
            f"{path} is a pickle. Loading a pickle runs the code inside it. "
            "Set TRUST_SNAPSHOT_PICKLE=1 for a snapshot this machine produced."
        )
    with path.open("rb") as handle:
        return pickle.load(handle)
"""

SKILLS.update({
    "data-rigor-and-leakage": ("ml/repos/mxslr_mlcraft", "skills/data-rigor-and-leakage", [], ""),
    "backtesting-configuration": (
        "ml/repos/skforecast_skforecast", "skills/backtesting-configuration",
        [
            rx("GUIDE.md", r"### Related skills\n\n(?:- [^\n]*\n)+\n", ""),
            sub("GUIDE.md", " Full pitfall catalog: the `troubleshooting-common-errors` skill.", ""),
        ],
        "The pointers to skforecast skills that are not copied are removed.",
    ),
    "statistical-analysis": (
        "ml/repos/K-Dense-AI_scientific-agent-skills", "skills/statistical-analysis",
        [
            rx("GUIDE.md", r"\n## Citing Scientific Agent Skills\n[\s\S]*\Z", ""),
            sub("GUIDE.md", "For model-specific APIs (OLS, GLM, ARIMA), see the **statsmodels** skill. For PyMC workflows, see the **pymc** skill.", "For PyMC workflows, see `../pymc-modeling/GUIDE.md`."),
            sub("scripts/assumption_checks.py", "    plt.show()\n", '    plt.savefig(f"assumption_check_{plt.gcf().number}.png", dpi=150)\n'),
        ],
        "The section that orders a citation of the publisher's paper and a download from arXiv is removed. The pointer to a `statsmodels` skill is removed. The script saves each plot to a file instead of calling `plt.show()`, which blocks a session with no display.",
    ),
    "pymc-modeling": (
        "ml/repos/pymc-labs_pymc-modeling", "plugins/pymc-core/skills/pymc-modeling",
        [
            sub("GUIDE.md", "Current modeling guidance uses the [checked stack](../pymc-extras/references/pymc-extras.md#resolve-compatibility-before-choosing-an-api) and the ArviZ DataTree API.", "Current modeling guidance uses PyMC 6, PyTensor 3 and the ArviZ DataTree API. Check the installed versions first."),
            sub("GUIDE.md", "use the dedicated `pymc-extras` skill when installed, starting with\n[feature selection and compatibility](../pymc-extras/references/pymc-extras.md).", "use the dedicated `pymc-extras` skill when installed."),
            sub("GUIDE.md", "| pymc-extras extensions (marginalization, state-space, distributions, tools) | [PyMC Extras skill](../pymc-extras/SKILL.md) |\n", ""),
            every(r"\[[^\]]+\]\(\.\./\.\./pymc-extras/[^)]+\)", "pymc-extras documentation"),
        ],
        "The links to the `pymc-extras` skill, which is not copied, are replaced with plain text.",
    ),
    "arviz-diagnostics": ("ml/repos/pymc-labs_pymc-modeling", "plugins/pymc-core/skills/arviz-diagnostics", [], ""),
    "analyze-memory-snapshot": (
        "ml/repos/meta-pytorch_skills", "skills/analyze-memory-snapshot",
        [
            sub("scripts/analyze_snapshot.py", "import json\nimport pickle\n", "import json\nimport os\nimport pickle\n"),
            sub("scripts/analyze_snapshot.py", PICKLE_OLD, PICKLE_NEW),
            sub("GUIDE.md", "python scripts/analyze_snapshot.py /path/to/snapshot.pickle", "TRUST_SNAPSHOT_PICKLE=1 python scripts/analyze_snapshot.py /path/to/snapshot.pickle"),
            sub("GUIDE.md", "python scripts/analyze_snapshot.py step100.pickle --diff step200.pickle", "TRUST_SNAPSHOT_PICKLE=1 python scripts/analyze_snapshot.py step100.pickle --diff step200.pickle"),
            rm("evals/checkers.py"), rm("evals/eval.yaml"),
            rm("evals/fixtures/leak_diff/snapshot_step_005.json"), rm("evals/fixtures/leak_diff/snapshot_step_050.json"),
            rm("evals/fixtures/oom_snapshot/oom_snapshot.json"), rm("evals/fixtures/summarize_fixture_snapshot/sample_snapshot.json"),
        ],
        "The script opens a pickle only when `TRUST_SNAPSHOT_PICKLE=1` is set, because loading a pickle runs the code inside it; the two commands of the guide set it. The `evals/` folder is not copied.",
    ),
    "train-sentence-transformers": (
        "ml/repos/huggingface_sentence-transformers", "skills/train-sentence-transformers",
        [
            sub("GUIDE.md", "- **Public Hub push at end-of-run, wrapped in try-except.** On HF Jobs (ephemeral env) ALSO enable in-trainer push (`push_to_hub=True` + `hub_strategy=\"every_save\"`). Details in `references/hf_jobs_execution.md`.", "- **No Hub push unless the user asks.** The templates push only when `PUSH_TO_HUB=1` is set. A pushed model is public unless the repository is created private. On HF Jobs, which the user must also ask for, the environment is ephemeral: agree on the push first, then enable in-trainer push (`push_to_hub=True` + `hub_strategy=\"every_save\"`). Details in `references/hf_jobs_execution.md`."),
            sub("GUIDE.md", "- End with `model.push_to_hub(...)` wrapped in `try/except`.", "- Keep the final `model.push_to_hub(...)` behind `PUSH_TO_HUB=1` and wrapped in `try/except`."),
            each("scripts/train_*.py", 'if SMOKE_TEST:\n        logging.info("SMOKE_TEST=1: skipping Hub push")', 'if SMOKE_TEST or os.environ.get("PUSH_TO_HUB") != "1":\n        logging.info("Hub push skipped. Set PUSH_TO_HUB=1 to publish the model.")  # Modified by mstack: the push is opt-in.'),
            each("scripts/train_*.py", 'report_to="none" if SMOKE_TEST else "trackio",', 'report_to="trackio" if os.environ.get("REPORT_TO_TRACKIO") == "1" and not SMOKE_TEST else "none",  # Modified by mstack: opt-in.'),
        ],
        "The default of pushing the trained model to a public Hub repository is turned off: the guide says so, and the thirteen training templates push only when `PUSH_TO_HUB=1`. They report to Trackio, which creates a Space on the first run, only when `REPORT_TO_TRACKIO=1`.",
    ),
    "trl-training": ("ml/repos/huggingface_trl", "skills/trl-training", [], ""),
    "mlx-lm-lora": (
        "ml/repos/ml-explore_mlx-lm", "mlx_lm/LORA.md",
        [
            write("GUIDE.md", MLX_HEAD),
            sub("LORA.md", "[example YAML](../examples/lora_config.yaml)", "example YAML (`mlx_lm/examples/lora_config.yaml` in the mlx-lm repository)"),
            sub("LORA.md", "with `convert.py` and the `-q` flag. See the [Setup](#setup) section for\n   more details.", "with `mlx_lm.convert` and the `-q` flag."),
        ],
        "The source is one document of the library, not a skill: `GUIDE.md` is written for mstack. Two links that pointed outside the document are replaced.",
    ),
    "huggingface-trackio": (
        "ml/repos/huggingface_skills", "skills/huggingface-trackio",
        [
            sub("references/retrieving_metrics.md", "[docs/source/cli_commands.md](docs/source/cli_commands.md)", "`docs/source/cli_commands.md` in the Trackio project"),
            sub("references/retrieving_metrics.md", "[docs/source/api_mcp_server.md](docs/source/api_mcp_server.md)", "`docs/source/api_mcp_server.md` in the Trackio project"),
            sub("GUIDE.md", "# Spaces are PUBLIC by default (good for shareable dashboards);\n# pass private=True if the metrics should not be public\ntrackio.init(project=\"my-project\", space_id=\"username/trackio\", private=True)", "# Logs to a local database. Add space_id=\"username/trackio\" only when the user asks\n# for a hosted dashboard: a Space is PUBLIC by default, so pass private=True with it.\ntrackio.init(project=\"my-project\")"),
            sub("GUIDE.md", "stop the run, adjust hyperparameters, and launch a new run", "stop the run, adjust hyperparameters, and launch a new run. Ask first when a run costs money"),
        ],
        "The minimal example logs locally instead of creating a Space, and relaunching a paid run asks first. Two external docs are named at their source.",
    ),
    "reading-logs": (
        "ml/repos/meridianlabs-ai_inspect-skills", "plugins/inspect-skills/skills/reading-logs",
        [
            sub("GUIDE.md", " For cross-log work (dataframes across samples or runs) or transcript pattern detection, see the **`analyzing-logs`** skill first; it routes among `inspect_ai.log`, `inspect_ai.analysis`, and Inspect Scout based on the question.", " Cross-log work (dataframes across samples or runs) and transcript pattern detection use `inspect_ai.analysis` and Inspect Scout, which this guide does not cover."),
            sub("GUIDE.md", "**ALWAYS fetch and read https://inspect.aisi.org.uk/eval-logs.html.md before doing any work that involves reading Inspect log files.** The log-reading API is specific to Inspect AI and these docs are the source of truth. Do not skip this step, even if you think you know the API.", "The log-reading API is specific to Inspect AI, and https://inspect.aisi.org.uk/eval-logs.html.md is the source of truth. Read it when the installed version behaves differently from this guide."),
            sub("GUIDE.md", "**ALWAYS fetch and read https://inspect.aisi.org.uk/tracing.html.md before doing any tracing work.** Key points:", "The reference is https://inspect.aisi.org.uk/tracing.html.md. Key points:"),
            sub("GUIDE.md", " Cross-log aggregates / transcript patterns route through the **`analyzing-logs`** skill.", ""),
            sub("GUIDE.md", "out of scope here; see the **`analyzing-logs`** skill", "out of scope here"),
        ],
        "The two orders to download a page before any work are now optional, and the pointers to the `analyzing-logs` skill, which is not copied, are removed.",
    ),
    "line-art-animation": (
        "review6/JDhruv14_line-art-animation", "",
        [rm("media/day.png"), rm("media/night.png"), rm("media/village.gif"), rm("media/walker.gif"), rm("package-lock.json"), rm(".gitignore"), rm("README.md")],
        "The demo media, the lockfile, and the README are not copied.",
    ),
    "security-best-practices": (
        "sec/openai_skills", "skills/.curated/security-best-practices",
        [rm("agents/openai.yaml")],
        "The `agents/` metadata file is not copied.",
    ),
    "debug-rl-training": (
        "ml/repos/modal-labs_modal-dojo", "skills/agent-driven-training",
        [
            write("GUIDE.md", RL_HEAD),
            rm("references/debug-systems.md"), rm("references/failure-signatures.md"),
            sub("references/debug-reward.md", "[**Generation trace**](../SKILL.md#trace-monitoring)", "**Generation trace**"),
            sub("references/debug-entropy.md", "[inspect responses](../SKILL.md#trace-monitoring)", "inspect responses"),
            sub("references/debug-evaluation.md", "[trace monitoring](../SKILL.md#trace-monitoring)", "trace monitoring"),
            sub("references/debug-async.md", " ([07](debug-systems.md))", ""),
        ],
        "Only six of the eight references are copied. The YAML description is quoted. `GUIDE.md` is written for mstack: the original skill, which runs training on Modal, and the two references tied to it are left out, and four links to them are replaced with plain text.",
    ),
    "game-autoresearch": (
        "games/gameautoresearch", ".agents/skills/game-autoresearch",
        [
            rm("agents/openai.yaml"),
            sub("GUIDE.md", "python3 .agents/skills/game-autoresearch/scripts/", "python3 scripts/", None),
            *REPLAY_EDITS, *LEDGER_EDITS,
        ],
        "The `agents/` metadata file is not copied, and script paths are relative. Replay verification runs in one session unless delegation is requested. The generated instructions preserve unrelated edits. Budget writes are serialized and retries use a unique job ID.",
    ),
})


OMH_NOTE = """
## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
"""


def omh(folder, head, *edits, changed=""):
    note = "`GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime."
    return ("omh/repo", f"agent-skills/{folder}", [write("GUIDE.md", head.lstrip("\n") + OMH_NOTE), *edits], f"{note} {changed}".strip())


SKILLS.update({
    "git-workflow": omh("omh-git-workflow", """
---
name: git-workflow
description: Repair git state. A merge or rebase conflict, a bisect for the commit that broke something, a history rewrite, a stack of branches to restack, a lost commit, a committed secret, shared checkouts and worktrees.
---

# Repairing git state

Read `references/git-repair-method.md`. Its sections go in the order you need them: what is pushed, the recovery point, conflicts, bisect, history rewrite, stacked branches, cherry-pick and lost commits, shared checkouts and worktrees.

- Before you change anything, name what is already pushed: each branch, its local and remote head, and whether others may have fetched it.
- Before any step that rewrites history, name its recovery point.
- A force push, a rewrite of a branch others use, or a reset that drops work needs the user's go-ahead.
- A committed secret is rotated first. The `security` skill covers the leak.
"""),
    "native-debugging": omh("omh-native-debugging", """
---
name: native-debugging
description: Debug a native binary. A crash, a hang, a memory fault or corruption, undefined behavior in C, C++, unsafe Rust, or Swift; choosing a sanitizer, Valgrind, rr, or a scripted debugger session; missing symbols.
---

# Debugging a native binary

Read `references/native-debug-loop.md`: state the fault, three hypotheses on different axes, the instrument for the class of fault, a scripted debugger session, missing symbols, and what counts as evidence.

- It narrows the general loop in the `debugging` module of `mstack`: reproduce the fault first, then choose the instrument.
- Prefer a scripted debugger run, such as `lldb --batch` or `gdb -batch`, to adding prints.
"""),
    "rust": omh("omh-rust", """
---
name: rust
description: Rust work. Ownership and lifetimes, errors and the public API, async and concurrency, command-line binaries, dependencies and the cargo checks, and when `unsafe` or FFI calls for Miri and sanitizers.
---

# Rust

| When | Read |
|---|---|
| Ownership, errors, async, a CLI binary, dependencies, the list of cargo checks | `references/rust-discipline.md` |
| The change adds or touches `unsafe`, FFI, raw pointers, or `transmute` | `references/ub-escalation.md` |

Check the trigger at the top of `ub-escalation.md` first. It decides whether Miri and the sanitizers are part of the checks.
"""),
    "geospatial-analysis": omh("omh-geospatial-analysis", """
---
name: geospatial-analysis
description: Intersect or measure polygon layers in GeoJSON with a checked coordinate system. Overlap areas, coverage, and pairwise sums against the union, with a script that can be replayed and a manifest of what it read.
---

# Geospatial overlay

Read `toolkit/README.md` and `references/execution-and-qa.md` before you run `toolkit/scripts/analyze.py`. `references/procedure.md` lists the three steps: validate, intersect, reconcile.

- The script needs Python with shapely and pyproj. Installing them needs the user's go-ahead. It reads GeoJSON only; for another format, ask for a GeoJSON export.
- Never guess a missing coordinate system. Measure areas in a projected system in metres, never in degrees or Web Mercator.
- When layers overlap, the sum of pairwise areas is not the area of the union. Report both.
- The fixture in `toolkit/examples/` is synthetic. Use it to test the setup, never as a finding.
""", rm("references/full-contract.md"), changed="`references/full-contract.md`, the routing contract of that runtime, is not copied."),
    "backend": omh("omh-backend", """
---
name: backend
description: Design a server or API change. The auth boundary of each route, error paths, response shape, pagination and cursors, idempotency, transactions under concurrency, timeouts and caches, receiving webhooks, consuming queues, connection pools, and the impact on the clients that already use it.
---

# Backend contracts

| When | Read |
|---|---|
| A new or changed endpoint, handler, or service contract | `references/service-contract.md` |
| Receiving a webhook, consuming a queue, sizing a connection pool | `references/inbound-and-async.md` |
| A change to something that clients, jobs, or other services already read | `references/consumer-impact.md` |

- Fill `service-contract.md` in its order: the auth boundary, then the error paths, then the response shape, and storage last.
- A schema migration follows the expand, migrate, contract steps in the `change-impact` module of `mstack`. Locks and indexes are in `guides/relational-db/`.
- Test the contract through the public interface, as the `testing` module of `mstack` says.
""", rm("references/schema-migration.md"), rm("references/contract-tests.md"),
        sub("references/service-contract.md", "Migration order goes in `references/schema-migration.md`.", "Migration order follows the expand, migrate, contract steps in the `change-impact` module of `mstack`."),
        changed="`references/schema-migration.md` and `references/contract-tests.md` are not copied: mstack's `change-impact` and `testing` modules cover them, and the one pointer to the first is replaced."),
    "relational-db": omh("omh-relational-db", """
---
name: relational-db
description: Relational database work on PostgreSQL or MySQL. The lock a statement takes, an online migration on a large table, choosing and sizing an index, N+1 queries, isolation and retries after a serialization error, when to partition.
---

# Relational databases

Read `references/engine-lock-tables.md`: PostgreSQL locks by statement, MySQL online DDL, the order of an online migration, choosing and sizing an index, N+1 queries, partitioning, and concurrency.

- Ask for the engine, its version, and the table sizes before you propose a statement.
- Give every step of a migration its lock and its rollback.
- Table design is `guides/postgresql-table-design/`. A statement against a production database goes through the `security` skill first.
"""),
    "data-pipelines": omh("omh-data-pipelines", """
---
name: data-pipelines
description: ETL, ELT, or streaming jobs. Reruns that are safe, schema changes with readers you do not know, replay and backfill, data-quality checks, lineage, late data, and what exactly-once means.
---

# Data pipelines

Read `references/pipeline-method.md`.

- Ask what makes a row unique at the sink before you plan a rerun.
- Bound the window and the targets before a replay or a backfill.
- Retries and state that several writers share are in `modules/shared-state.md`.
"""),
    "iac-change": omh("omh-iac-change", """
---
name: iac-change
description: An infrastructure-as-code change in Terraform, OpenTofu, Pulumi, CloudFormation, Helm, or Kubernetes manifests. Drift before the change, the blast radius read from the plan, the cost delta, and a staged apply.
---

# Infrastructure-as-code changes

Read `references/iac-change-method.md`.

- Read the saved plan or the diff before you judge anything, and separate existing drift from the proposed change.
- An apply, or any command against a cloud account, goes through the `security` skill first and needs the user's go-ahead.
- A saved plan file can hold secret values. Do not paste it into output.
"""),
    "data-share-review": omh("omh-data-share-review", """
---
name: data-share-review
description: Before a dataset, log, ticket export, or database dump leaves the team. Classify the fields, keep only what the destination needs, pseudonymize with a mapping that stays local, count what remains, and record what was shared.
---

# Data leaving the team

Read `references/data-share-method.md`, then `toolkit/README.md` before you run `toolkit/scripts/residual_scan.py`. The script uses only the Python standard library and no network.

- Ask where the file goes and what the destination needs it for before you touch a field.
- The script counts pattern hits. Its `redacted` verdict does not count the groups smaller than k that section 4 of the method describes: count those yourself.
- Section 6 describes what the Hermes agent redacts on its own. Nothing here does that for you.
"""),
    "release-cut": omh("omh-release-cut", """
---
name: release-cut
description: Ship a versioned release. What goes in and the version, the cut and tag sequence, a staged rollout with its thresholds, and the rollback trigger and its exact command, decided before the first stage.
---

# Releases and rollback

Read `references/release-and-rollback-method.md`.

- Name what goes in, what is held back, and the version before the cut.
- Before the first stage ships, name the rollback trigger, the signals it compares against a baseline taken before the deploy, and the exact rollback command.
- Tagging, publishing, and deploying are the user's to approve.
"""),
    "mobile-release": omh("omh-mobile-release", """
---
name: mobile-release
description: Release an iOS or Android app through the App Store or Google Play. Signing, the privacy manifest and the data safety form, TestFlight and staged rollout, the thresholds that halt a rollout, a hotfix, and a rejected review.
---

# Store releases

Read `references/mobile-release-method.md`.

- Ask which platforms, which version and build number, and how signing is held.
- Decide what halts the rollout before the first step.
- Uploading and submitting are the user's to approve.
"""),
    "model-compression": omh("omh-model-compression", """
---
name: model-compression
description: Make a model smaller or cheaper through its weights. Size the target, choose the cheapest method, quantize with llm-compressor, llama.cpp GGUF, GPTQ, AWQ, bitsandbytes, or torchao, and prove the result on the user's task, not only on perplexity.
---

# Compressing a model

Read `references/compression-method.md`.

- Ask for the hardware, the memory budget, and the runtime that will load the result before you name a method.
- Score the uncompressed model on held-out examples of the task first, and the compressed one on the same examples. `modules/experiment-rigor.md` applies.
- The commands carry a date. Check each flag against the installed version.
""", sub("references/compression-method.md", "[GPTQ](./gptq)", "GPTQ"),
        changed="The broken relative GPTQ link is plain text."),
    "inference-serving": omh("omh-inference-serving", """
---
name: inference-serving
description: Serve an LLM on your own GPUs. Choose the engine, run vLLM in Docker or Kubernetes, size the weights and the KV cache, map a symptom to a flag, decide who may reach the endpoint, and benchmark with the standard metrics.
---

# Serving a model

| When | Read |
|---|---|
| Choosing an engine, deploying, a symptom to fix, exposing the endpoint | `references/serving-runbooks.md` |
| Measuring throughput and latency | `references/serving-bench.md` |
| Whether it fits: the weights plus the KV cache for a context length and a batch | `toolkit/README.md`, then `toolkit/scripts/vram_kv_calc.py` |

- The calculator uses only the Python standard library and no network.
- Bind the server to localhost or to a service inside the cluster until the user decides who may reach it.
"""),
    "show-reel": omh("omh-show-reel", """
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
""", changed="Its toolkit comes from revfactory/showreel, MIT, copyright 2026 Minho Hwang; that license travels in `toolkit/LICENSE.upstream`."),
    "sprite-forge": omh("omh-sprite-forge", """
---
name: sprite-forge
description: Turn sprite sheets from an image model into aligned frames of equal size for a game, with numeric checks on scale and baseline that decide whether to regenerate the sheet.
---

# Sprite frames

Read `toolkit/README.md` and `references/execution-and-qa.md` before you run `toolkit/scripts/forge.py`. Fill the record in `references/character-art-direction.md` before you cut frames. `references/procedure.md` lists the steps.

- The script needs Python with Pillow. Installing it needs the user's go-ahead.
- The source sheet is a grid on flat `#FF00FF` from an image tool. A strip of one row is regenerated as a grid, never processed.
- The numeric checks decide. A failed check means regenerating the sheet, not fixing frames by hand.
""", rm("references/full-contract.md"), changed="`references/full-contract.md`, the routing contract of that runtime, is not copied."),
})


def git(clone, *args):
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout.strip()


def copy_tree(src, dst):
    if src.is_file():
        # A single document, not a skill folder: an edit must write GUIDE.md.
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst / src.name)
        return
    for path in sorted(src.rglob("*")):
        rel = path.relative_to(src)
        if any(part in SKIP_NAMES for part in rel.parts) or path.suffix in SKIP_SUFFIXES:
            continue
        if path.is_symlink():
            sys.exit(f"symlink in source, not copied: {path}")
        if path.is_file():
            target = dst / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
    skill = dst / "SKILL.md"
    if not skill.is_file():
        sys.exit(f"no SKILL.md in {src}")
    skill.rename(dst / "GUIDE.md")


def apply(dst, edit):
    kind, rel = edit[0], edit[1]
    path = dst / rel
    if kind == "rm":
        path.unlink()
        return
    if kind == "write":
        path.write_text(edit[2], encoding="utf-8")
        return
    if kind == "rmglob":
        paths = [one for one in sorted(dst.glob(rel)) if one.is_file()]
        if not paths:
            sys.exit(f"{dst}: no file matches {rel}")
        for one in paths:
            one.unlink()
        for folder in sorted({one.parent for one in paths}, reverse=True):
            if not any(folder.iterdir()):
                folder.rmdir()
        return
    if kind == "keep":
        missing = [name for name in edit[2] if not (path / name).is_file()]
        if missing:
            sys.exit(f"{path}: not found: {', '.join(missing)}")
        for one in sorted(path.iterdir()):
            if one.name not in edit[2]:
                one.unlink()
        return
    if kind == "mwg":
        rewrite_mwg(dst)
        return
    if kind == "each":
        paths = sorted(dst.glob(rel))
        if not paths:
            sys.exit(f"{dst}: no file matches {rel}")
        for one in paths:
            text = one.read_text(encoding="utf-8")
            if text.count(edit[2]) != 1:
                sys.exit(f"{one}: expected 1 of {edit[2][:60]!r}, found {text.count(edit[2])}")
            one.write_text(text.replace(edit[2], edit[3]), encoding="utf-8")
        return
    if kind == "every":
        total = 0
        for md in sorted(dst.rglob("*.md")):
            text, found = re.subn(edit[2], lambda _m: edit[3], md.read_text(encoding="utf-8"))
            if found:
                md.write_text(text, encoding="utf-8")
            total += found
        if not total:
            sys.exit(f"{dst}: pattern matched nowhere: {edit[2][:60]!r}")
        return
    text = path.read_text(encoding="utf-8")
    if kind == "sub":
        _, _, old, new, count = edit
        found = text.count(old)
        if found == 0 or (count is not None and found != count):
            sys.exit(f"{path}: expected {count or 'at least 1'} of {old[:60]!r}, found {found}")
        text = text.replace(old, new)
    else:
        _, _, pattern, new = edit
        text, found = re.subn(pattern, lambda _m: new, text)
        if found != 1:
            sys.exit(f"{path}: pattern matched {found} times: {pattern[:60]!r}")
    path.write_text(text, encoding="utf-8")


def rewrite_mwg(dst):
    path = dst / "GUIDE.md"
    text = path.read_text(encoding="utf-8")
    start = text.index("## Guidelines")
    tail = text[start:]
    first = "- Always search **first** to find the most relevant guides. Do not hallucinate guides or ignore them; they represent the preferred local standard for the user's project.\n"
    if first not in tail:
        sys.exit("modern-web-guidance: the Guidelines section changed")
    path.write_text(MWG_HEAD + tail.replace(first, ""), encoding="utf-8")


def merge_rows(text, rows, notices):
    """Put each row in place of the row of the same copy, or after the last row; add missing notices."""
    lines = text.rstrip("\n").split("\n")
    for row in rows:
        key = row.split(" | ", 1)[0] + " |"
        at = [i for i, line in enumerate(lines) if line.startswith(key)]
        if at:
            lines[at[0]] = row
        else:
            last = max(i for i, line in enumerate(lines) if line.startswith("| `"))
            lines.insert(last + 1, row)
    for repo, line in notices:
        if not any(old.startswith(f"- {repo}:") for old in lines):
            lines.append(line)
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True, type=pathlib.Path)
    parser.add_argument("--only", help="comma-separated copies to rebuild; every other copy stays as it is")
    args = parser.parse_args()
    src = args.src.resolve()

    if sorted(PACK_OF) != sorted(SKILLS):
        sys.exit("PACKS and SKILLS name different skills")
    only = set(args.only.split(",")) if args.only else None
    if only and only - set(SKILLS):
        sys.exit(f"not in SKILLS: {', '.join(sorted(only - set(SKILLS)))}")
    names = [name for name in SKILLS if only is None or name in only]
    packs = [pack for pack in PACKS if any(PACK_OF[name] == pack for name in names)]
    with tempfile.TemporaryDirectory(prefix=".mstack-build-", dir=SKILLS_DIR.parent) as tmp:
        stage = pathlib.Path(tmp)
        if only:
            for pack in packs:
                live = SKILLS_DIR / pack / "guides"
                if live.exists():
                    if live.is_symlink() or any(p.is_symlink() for p in live.rglob("*")):
                        sys.exit(f"{live}: unexpected symlink in generated files")
                    shutil.copytree(live, stage / pack / "guides")
        build(src, stage, names, only)
        publish(stage, packs)
    print(f"Published {len(names)} guides in {len(packs)} packs")


def publish(stage, packs):
    """Keep originals outside the staging tree until the last rename succeeds."""
    backup = pathlib.Path(tempfile.mkdtemp(prefix=".mstack-backup-", dir=SKILLS_DIR.parent))
    swaps = []
    try:
        for pack in packs:
            live = SKILLS_DIR / pack / "guides"
            new = stage / pack / "guides"
            old = backup / pack
            live.parent.mkdir(parents=True, exist_ok=True)
            if live.is_symlink():
                sys.exit(f"{live}: refusing to replace a symlink")
            if live.exists():
                live.rename(old)
            swaps.append((live, old, new))
            new.rename(live)
    except BaseException:
        for live, old, new in reversed(swaps):
            if not new.exists():
                live.rename(new)
            if old.exists():
                old.rename(live)
        backup.rmdir()
        raise
    shutil.rmtree(backup)


def build(src, stage, names, only):

    info = {}
    needed = {SKILLS[name][0] for name in names}
    for clone, (repo, spdx, license_file) in REPOS.items():
        if clone not in needed:
            continue
        commit, date = git(src / clone, "log", "-1", "--format=%H %cs").split()
        holder = ""
        if license_file:
            text = (src / clone / license_file).read_text(encoding="utf-8", errors="replace")
            name = f"{spdx}-{repo.replace('/', '-')}.txt"
            match = re.search(r"(?m)^\s*Copyright[^\n]*\d{4}[^\n]*$", text)
            holder = match.group(0).strip() if match else ""
        else:
            name = f"{spdx}-{repo.replace('/', '-')}.txt"
            text = NO_LICENSE_FILE.format(repo=repo)
            holder = "no license file upstream; the README and the skills' `license` field say MIT"
        info[clone] = (repo, spdx, commit[:12], date, name, holder.rstrip("."), text)

    rows = {pack: [] for pack in PACKS}
    used = {pack: [] for pack in PACKS}
    for name in names:
        clone, folder, edits, changed = SKILLS[name]
        pack = PACK_OF[name]
        dst = stage / pack / "guides" / name
        if clone not in used[pack]:
            used[pack].append(clone)
        if dst.exists():
            shutil.rmtree(dst)
        copy_tree(src / clone / folder, dst)
        for edit in edits:
            apply(dst, edit)
        if not (dst / "GUIDE.md").is_file() or not (dst / "GUIDE.md").stat().st_size:
            sys.exit(f"{name}: no GUIDE.md after the edits")
        repo, spdx, commit, date, license_name, _, _ = info[clone]
        files = sum(1 for p in dst.rglob("*") if p.is_file())
        renamed = "" if (src / clone / folder).is_file() else "`SKILL.md` is renamed `GUIDE.md`."
        note = (renamed + (" " + changed if changed else "")).strip()
        if changed and spdx == "Apache-2.0":
            guide = dst / "GUIDE.md"
            guide.write_text(guide.read_text(encoding="utf-8").rstrip("\n") + f"\n\n---\nModified by mstack from {repo} (Apache-2.0). {changed} See `../THIRD_PARTY.md`.\n", encoding="utf-8")
        rows[pack].append(f"| `{name}/` | `{folder or '.'}`, [{repo}](https://github.com/{repo}) | `{commit}`, {date} | {spdx} | {files} | {note} |")

    total = 0
    for pack in PACKS:
        if only is not None and not rows[pack]:
            continue
        guides = stage / pack / "guides"
        (guides / "licenses").mkdir(parents=True, exist_ok=True)
        notices = []
        for clone in used[pack]:
            repo, spdx, _, _, license_name, holder, text = info[clone]
            (guides / "licenses" / license_name).write_text(text, encoding="utf-8")
            notice = ""
            if clone in NOTICES:
                notice_name = f"NOTICE-{repo.replace('/', '-')}.txt"
                shutil.copyfile(src / clone / NOTICES[clone], guides / "licenses" / notice_name)
                notice = f", `licenses/{notice_name}`"
            notices.append((repo, f"- {repo}: {holder or 'see the license file'}. `licenses/{license_name}`{notice}"))
        third = guides / "THIRD_PARTY.md"
        if only is not None and third.is_file():
            third.write_text(merge_rows(third.read_text(encoding="utf-8"), rows[pack], notices), encoding="utf-8")
            total += sum(1 for p in guides.rglob("*") if p.is_file())
            print(f"{pack}: {len(rows[pack])} guides staged")
            continue
        lines = [
            "# Third-party sources",
            "",
            "Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.",
            "",
            "| Folder | Source | Commit, date | License | Files | What changed |",
            "|---|---|---|---|---|---|",
            *rows[pack],
            "",
            "## Copyright notices",
            "",
            *[line for _, line in notices],
        ]
        third.write_text("\n".join(lines) + "\n", encoding="utf-8")
        total += sum(1 for p in guides.rglob("*") if p.is_file())
        print(f"{pack}: {len(rows[pack])} skills")
    print(f"{total} files staged")


if __name__ == "__main__":
    main()
