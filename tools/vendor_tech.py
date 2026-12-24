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
    "mstack": ["playwright-cli", "obsidian-markdown", "obsidian-bases", "json-canvas", "obsidian-cli", "git-workflow", "native-debugging", "rust", "geospatial-analysis"],
    "architect": ["supabase", "postgresql-table-design", "ai-sdk", "workers-best-practices", "wrangler", "durable-objects", "error-discovery", "eval-audit", "write-code-eval", "write-judge-prompt", "validate-evaluator", "generate-synthetic-data", "evaluate-rag", "backend", "relational-db", "data-pipelines", "iac-change"],
    "design": ["shadcn", "vercel-react-best-practices", "vercel-react-view-transitions", "vercel-react-native-skills", "animate-expo", "modern-web-guidance", "web-performance-audit", "chrome-extensions", "better-ui", "better-typography", "better-colors", "better-layout", "better-motion", "better-accessibility", "better-writing", "better-interface", "interface-review", "variant", "build-design", "state-machine", "explain-interface", "gestures", "animation-performance", "choreograph", "mobile-native", "break-ui", "remove-animations", "learn-taste", "visual-verify", "create-design-md", "frontend-design", "jury"],
    "motion": ["gsap-plugins", "gsap-react", "gsap-scrolltrigger", "manim-video", "p5js", "device-frames", "photographing-software", "filming-software", "ascii-art", "line-art-animation", "show-reel"],
    "learn": ["socratic-tutor", "teach"],
    "ml": ["backtesting-configuration", "statistical-analysis", "pymc-modeling", "arviz-diagnostics", "analyze-memory-snapshot", "train-sentence-transformers", "trl-training", "mlx-lm-lora", "debug-rl-training", "model-compression", "inference-serving"],
    "games": ["game-autoresearch", "sprite-forge"],
    "plan": ["release-cut", "mobile-release"],
    "security": ["wrdn-authz", "wrdn-data-exfil", "wrdn-code-execution", "wrdn-pii", "wrdn-dos-review", "wrdn-gha-workflows", "attack-classes", "supabase-postgres-best-practices", "security-best-practices", "data-share-review"],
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
    "review2/GoogleChrome_modern-web-guidance": ("GoogleChrome/modern-web-guidance", "Apache-2.0", "LICENSE"),
    "x/repos/obsidianmd_obsidian-skills": ("obsidianmd/obsidian-skills", "MIT", "LICENSE"),
    "x/repos/microsoft_playwright-cli": ("microsoft/playwright-cli", "Apache-2.0", "LICENSE"),
    "review/wshobson_agents": ("wshobson/agents", "MIT", "LICENSE"),
    "x/repos/NousResearch_hermes-agent": ("NousResearch/hermes-agent", "MIT", "LICENSE"),
    "review3/emilkowalski_skill": ("emilkowalski/skill", "MIT", "LICENSE"),
    "tech-src/ai-evals-course_evals-skills": ("ai-evals-course/evals-skills", "Apache-2.0", "LICENSE"),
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
    "ml/repos/skforecast_skforecast": ("skforecast/skforecast", "BSD-3-Clause", "LICENSE"),
    "ml/repos/K-Dense-AI_scientific-agent-skills": ("K-Dense-AI/scientific-agent-skills", "MIT", "LICENSE.md"),
    "ml/repos/pymc-labs_pymc-modeling": ("pymc-labs/pymc-modeling", "MIT", "LICENSE"),
    "ml/repos/meta-pytorch_skills": ("meta-pytorch/skills", "BSD-3-Clause", "LICENSE"),
    "ml/repos/huggingface_sentence-transformers": ("huggingface/sentence-transformers", "Apache-2.0", "LICENSE"),
    "ml/repos/huggingface_trl": ("huggingface/trl", "Apache-2.0", "LICENSE"),
    "ml/repos/ml-explore_mlx-lm": ("ml-explore/mlx-lm", "MIT", "LICENSE"),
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


def cut(path, heading):
    """Remove a section: from its heading line to the next heading of the same or a higher level."""
    return ("cut", path, heading)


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
    "modern-web-guidance": (
        "review2/GoogleChrome_modern-web-guidance",
        "skills/modern-web-guidance",
        [
            ("mwg", ""),
            *[rm_glob(f"guides/{area}/**/*") for area in ("security", "built-in-ai", "webmcp", "pwa", "wasm", "privacy")],
            rm("guides/accessibility/accessibility.md"),
            every(r' \(via `npx -y modern-web-guidance@latest retrieve "[^"`]+"`\)', ""),
        ],
        "`GUIDE.md` is rewritten to search the copied guides in `guides/`. The order to run it first on every web task, the `npx -y modern-web-guidance@latest` commands, the `legacy-scan` flow, and the required disclosure section are removed. The guides for security, built-in AI, WebMCP, PWA, WebAssembly, and privacy, and the general accessibility guide, are not included. In the other guides, the `npx` command after the name of a sibling guide is removed.",
    ),
    "chrome-extensions": ("review2/GoogleChrome_modern-web-guidance", "skills/chrome-extensions", [], ""),
    "obsidian-markdown": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/obsidian-markdown", [], ""),
    "obsidian-bases": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/obsidian-bases", [], ""),
    "json-canvas": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/json-canvas", [], ""),
    "obsidian-cli": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/obsidian-cli", [], ""),
    "playwright-cli": (
        "x/repos/microsoft_playwright-cli",
        "skills/playwright-cli",
        [sub("GUIDE.md", "allowed-tools: Bash(playwright-cli:*) Bash(npx playwright:*) Bash(npx --no-install playwright:*)\n", "")],
        "The pre-approved tool list is removed.",
    ),
    "manim-video": ("x/repos/NousResearch_hermes-agent", "skills/creative/manim-video", [], ""),
    "p5js": (
        "x/repos/NousResearch_hermes-agent",
        "skills/creative/p5js",
        [sub("GUIDE.md", 'use `skill_view(name="p5js", file_path="references/...")` to load specific reference files as needed during implementation', "read the specific file under `references/` when the implementation needs it")],
        "The call to `skill_view`, a tool only Hermes has, is replaced.",
    ),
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
    **{
        name: ("tech-src/ai-evals-course_evals-skills", f"skills/{name}", [], "")
        for name in ("error-discovery", "eval-audit", "write-code-eval", "write-judge-prompt", "validate-evaluator", "generate-synthetic-data", "evaluate-rag")
    },
}

NO_LICENSE_FILE = """{repo} ships no license file. Its README says "License: MIT", and
the skills copied here carry `license: MIT` and `author: vercel` in their
metadata. The standard MIT text follows, with the author named there.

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
3. Read the guide that matches, in full. Read the area's general guide too when there is one. A guide that another one names, such as `css-layout`, is the file with that name under `guides/`. If nothing matches, go on without one.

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

STRIDE_NOTE = """
**Overlapping folds change what `metric` measures.** With `fold_stride=1` and no
skipped folds, the last fold that covers a date predicts it at the first step, so
`metric` is close to the 1-step error. On a simulated random walk with `steps=12`
and skforecast 0.27.0, `metric` was 0.83 and the mean error over the 12 steps was
2.04. Without overlap (`fold_stride=None`) `metric` was 1.96. To choose a model for
the whole horizon, avoid overlap or use the error by step below.
"""

MASK_NOTE = """
**Check which tokens enter the loss.** With `messages` data the default is the whole sequence, so the model also learns to write the user turns. Set `assistant_only_loss=True`, or use `prompt`/`completion` data, where the default is the completion only. `assistant_only_loss` needs `{% generation %}` markers in the chat template; TRL swaps in its own template for the models it knows. Before a long run, decode the tokens of one batch whose label is not `-100`.
"""

SKILLS.update({
    "backtesting-configuration": (
        "ml/repos/skforecast_skforecast", "skills/backtesting-configuration",
        [
            rx("GUIDE.md", r"### Related skills\n\n(?:- [^\n]*\n)+\n", ""),
            sub("GUIDE.md", " Full pitfall catalog: the `troubleshooting-common-errors` skill.", ""),
            sub("GUIDE.md", "\nError and coverage by forecast horizon use every row,", STRIDE_NOTE + "\nError and coverage by forecast horizon use every row,"),
            sub("GUIDE.md", "| Sliding window evaluation (1-step shift) | `fold_stride=1` |", "| Sliding window evaluation (1-step shift) | `fold_stride=1`, and report the error by `step`, not `metric` |"),
            sub("GUIDE.md", "fold_stride = 1  # Sliding window (many overlapping folds)", "fold_stride = 1  # Sliding window (many overlapping folds): report the error by `step`, not `metric`"),
        ],
        "The pointers to skforecast skills that are not copied are removed. A warning is added: with overlapping folds the aggregate metric describes the first steps, not the whole horizon.",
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
    "trl-training": (
        "ml/repos/huggingface_trl", "skills/trl-training",
        [sub("GUIDE.md", "\n## GRPO: online RL\n", MASK_NOTE + "\n## GRPO: online RL\n")],
        "A paragraph is added on which tokens enter the SFT loss by default.",
    ),
    "mlx-lm-lora": (
        "ml/repos/ml-explore_mlx-lm", "mlx_lm/LORA.md",
        [
            write("GUIDE.md", MLX_HEAD),
            sub("LORA.md", "[example YAML](../examples/lora_config.yaml)", "example YAML (`mlx_lm/examples/lora_config.yaml` in the mlx-lm repository)"),
            sub("LORA.md", "with `convert.py` and the `-q` flag. See the [Setup](#setup) section for\n   more details.", "with `mlx_lm.convert` and the `-q` flag."),
        ],
        "The source is one document of the library, not a skill: `GUIDE.md` is written for mstack. Two links that pointed outside the document are replaced.",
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


def omh(folder, head, *edits, changed=""):
    note = "`GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime."
    return ("omh/repo", f"agent-skills/{folder}", [write("GUIDE.md", head.lstrip("\n")), *edits], f"{note} {changed}".strip())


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

Read `toolkit/README.md` and `references/execution-and-qa.md` before you run `toolkit/scripts/analyze.py`. The steps are: validate the inputs, intersect, reconcile the areas.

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

Read `toolkit/README.md` and `references/execution-and-qa.md` before you run `toolkit/scripts/forge.py`. Fill the record in `references/character-art-direction.md` before you cut frames.

- The script needs Python with Pillow. Installing it needs the user's go-ahead.
- The source sheet is a grid on flat `#FF00FF` from an image tool. A strip of one row is regenerated as a grid, never processed.
- The numeric checks decide. A failed check means regenerating the sheet, not fixing frames by hand.
""", rm("references/full-contract.md"), changed="`references/full-contract.md`, the routing contract of that runtime, is not copied."),
})


# --- What a review of every copy took out or corrected ---
# A copy keeps what a model does not already know or gets wrong: data, limits, scripts,
# concrete values. Role play, tone notes, feedback forms, contributor files and names of
# things that only exist in the source project go.

def drop_line(path, start):
    """Remove the one line that starts with this text."""
    return rx(path, r"(?m)^" + re.escape(start) + r"[^\n]*\n", "")


def drop_paragraph(path, start):
    """Remove the one-line paragraph that starts with this text, and the blank line after it."""
    return rx(path, r"(?m)^" + re.escape(start) + r"[^\n]*\n\n", "")


ENGINEER = sub("GUIDE.md", "You are a senior application security engineer. You hunt ", "Look for ")
NO_ROLE = "The opening role play is removed."
NO_FEEDBACK = [cut("GUIDE.md", "## Skill feedback"), rm("references/skill-feedback.md")]
NO_FEEDBACK_NOTE = "The section and the file about sending feedback to the maintainers are removed."
SPEND = "Name the call, how many runs it takes, and the expected cost, or say that the cost is unknown, and get a yes first."

SAFE_FETCH = '''```python
import ipaddress, socket
from urllib.parse import urlsplit
import urllib3

def fetch_public(url):
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname:
        raise ValueError("scheme")
    port = parts.port or 443
    found = [info[4][0] for info in socket.getaddrinfo(parts.hostname, port, type=socket.SOCK_STREAM)]
    for one in found:
        ip = ipaddress.ip_address(one)
        if not ip.is_global or ip.is_multicast:
            raise ValueError("disallowed address")
    # Connect to the address that was checked; the name stays in TLS and in Host.
    # cert_reqs is explicit because urllib3 1.x does not verify by default.
    pool = urllib3.HTTPSConnectionPool(found[0], port, cert_reqs="CERT_REQUIRED",
                                       server_hostname=parts.hostname, assert_hostname=parts.hostname)
    target = (parts.path or "/") + (f"?{parts.query}" if parts.query else "")
    return pool.request("GET", target, headers={"Host": parts.netloc}, redirect=False, timeout=10)
```'''

SECURITY_HEAD = """---
name: security-best-practices
description: Secure defaults and review checks by framework, for Go, Express, Next.js, React, Vue, jQuery, Django, FastAPI and Flask. Use when writing or reviewing a web backend or frontend in one of them.
---

# Secure defaults by framework

Open every file that matches the project, the backend and the frontend both. Each one lists rules with an ID, the insecure pattern, how to detect it, and the fix.

| Stack | Read |
|---|---|
| Go backend | `references/golang-general-backend-security.md` |
| Express | `references/javascript-express-web-server-security.md` |
| Next.js | `references/javascript-typescript-nextjs-web-server-security.md` |
| React | `references/javascript-typescript-react-web-frontend-security.md` |
| Vue | `references/javascript-typescript-vue-web-frontend-security.md` |
| jQuery | `references/javascript-jquery-web-frontend-security.md` |
| A frontend with no framework above, or not chosen yet | `references/javascript-general-web-frontend-security.md` |
| Django | `references/python-django-web-server-security.md` |
| FastAPI | `references/python-fastapi-web-server-security.md` |
| Flask | `references/python-flask-web-server-security.md` |

## What reviews get wrong

- **Missing TLS in development is not a finding.** TLS often ends at a proxy that is not in the repo.
- **A `Secure` cookie breaks a site served over plain HTTP.** Set it when the deployment uses TLS, behind a setting that local development can turn off.
- **Do not recommend HSTS in passing.** Browsers remember it: a mistake locks users out for as long as `max-age` lasts.
- **A rule the project overrides on purpose is not a finding.** Read its docs first, and say which rule is overridden.
- **A fix can break callers that relied on the insecure behavior.** Look for them before you change it, and fix one finding at a time.
"""

# name -> (edits applied after the ones in SKILLS, what they change)
REVIEW = {
    # architect
    "supabase": (
        [
            rm("CHANGELOG.md"), rm_glob("references/*"), rm_glob("assets/*"),
            cut("GUIDE.md", "## Reference Guides"),
            rx("GUIDE.md", r"\*\*2\. Verify your work\.\*\*\n[^\n]*\n\n\*\*3\. Recover from errors, don't loop\.\*\*\n[^\n]*\n\n", ""),
            sub("GUIDE.md", "**4. Exposing tables", "**2. Exposing tables"),
            sub("GUIDE.md", "**5. RLS in exposed", "**3. RLS in exposed"),
            sub("GUIDE.md", "**6. Security checklist", "**4. Security checklist"),
        ],
        "The changelog, the feedback form and two general work rules are removed.",
    ),
    "postgresql-table-design": (
        [
            sub(
                "GUIDE.md",
                "(`WHERE a = ? AND b > ?` uses `(a,b)`; `WHERE b = ?` does not). Most selective columns first.",
                "(`WHERE a = ? AND b > ?` uses `(a,b)`; `WHERE b = ?` alone does not, except through the skip scan of PG18+ when `a` has few distinct values). Columns compared with `=` first, then the range or sort column.",
            ),
            sub(
                "GUIDE.md",
                "- **Constraint exclusion**: the planner prunes partitions through their `CHECK` constraints; declarative partitioning (PG10+) creates them for you.",
                "- **Pruning**: declarative partitioning (PG10+) prunes through the partition bounds, at plan time and at run time (PG11+). It needs no `CHECK` constraints; constraint exclusion through `CHECK` is for inheritance.",
            ),
            sub(
                "references/details.md",
                "- **Constraint exclusion**: requires `CHECK` constraints on partitions for the planner to prune; auto-created for declarative partitioning (PG10+).",
                "- **Pruning**: through the partition bounds; no `CHECK` constraints are needed or created. Constraint exclusion, which does read `CHECK` constraints, is for inheritance and works only at plan time.",
            ),
        ],
        "The column order of a composite index and the way partitions are pruned are corrected against the PostgreSQL documentation.",
    ),
    "ai-sdk": (
        [
            rx("GUIDE.md", r"(?s)## AI Gateway: The Fastest Way to Start\n\n.*?(?=### Choosing a Model\n)", ""),
            sub("GUIDE.md", "### Choosing a Model", "## Choosing a Model"),
            sub("GUIDE.md", "Never use model IDs from memory — models are released and retired frequently. Fetch the current list before writing code that references a model.", "Never use model IDs from memory — models are released and retired frequently. Take them from the provider's own list. For `provider/model` strings that go through the Vercel AI Gateway (`AI_GATEWAY_API_KEY`), fetch the gateway's list before writing code that references a model."),
            cut("GUIDE.md", "## DevTools"),
        ],
        "The sections that promote the AI Gateway and DevTools are removed; the model list stays.",
    ),
    "workers-best-practices": (
        [
            *NO_FEEDBACK,
            sub("GUIDE.md", "load the `durable-objects` skill", "`../durable-objects/GUIDE.md`"),
            sub("GUIDE.md", "load the `cf-cli` skill, or the `wrangler` skill in a project with a Wrangler configuration file", "`../wrangler/GUIDE.md` in a project with a Wrangler configuration file, else [Use cf with coding agents](https://developers.cloudflare.com/cf/agents/index.md)"),
        ],
        f"{NO_FEEDBACK_NOTE} Skill names are replaced by links.",
    ),
    "wrangler": (
        [*NO_FEEDBACK, sub("GUIDE.md", "instead: load the `cf-cli` skill if it is installed, or follow [Use cf", "instead: follow [Use cf")],
        f"{NO_FEEDBACK_NOTE} The name of a skill that is not copied is removed.",
    ),
    "durable-objects": (
        [*NO_FEEDBACK, rm("references/workers.md"), sub("GUIDE.md", "[Workers reference](./references/workers.md)", "[Workers reference](../workers-best-practices/GUIDE.md)")],
        f"{NO_FEEDBACK_NOTE} `references/workers.md` is replaced by a link to `../workers-best-practices/`.",
    ),
    "eval-audit": (
        [sub("GUIDE.md", " Use `build-review-interface`.", "")],
        "The name of a skill that is not copied is removed.",
    ),
    "evaluate-rag": (
        [
            rx("GUIDE.md", r"```\nRecall@k = [^`]*```\n\n", ""),
            rx("GUIDE.md", r"```\nPrecision@k = [^`]*```\n\n", ""),
            rx("GUIDE.md", r"```\nMRR = [^`]*```\n\n", ""),
            rx("GUIDE.md", r"```\nDCG@k [^`]*```\n\n", ""),
            rx("GUIDE.md", r"Example search grid:\n\n(?:\|[^\n]*\n)+\n", "Start with 128, 256 and 512 tokens, each with no overlap and with half the chunk as overlap.\n\n"),
        ],
        "The textbook formulas of the metrics are removed, and the example grid keeps its sizes without its invented scores.",
    ),
    # design
    "shadcn": ([rm("evals/evals.json")], "The evals of the skill are not copied."),
    "vercel-react-best-practices": (
        [
            rm_glob("rules/js-*.md"), rm("rules/_template.md"),
            cut("GUIDE.md", "### 7. JavaScript Performance (LOW-MEDIUM)"),
            cut("rules/_sections.md", "## 7. JavaScript Performance (js)"),
            drop_line("GUIDE.md", "| 7 | JavaScript Performance"),
            sub("GUIDE.md", "| 8 | Advanced Patterns", "| 7 | Advanced Patterns"),
            sub("GUIDE.md", "### 8. Advanced Patterns", "### 7. Advanced Patterns"),
            sub("rules/_sections.md", "## 8. Advanced Patterns", "## 7. Advanced Patterns"),
            sub("GUIDE.md", "Contains 70 rules across 8 categories", "Contains 56 rules across 7 categories"),
        ],
        "The 14 `js-*` rules, micro-optimizations that a measurement rarely points at, and the rule template are removed.",
    ),
    "web-performance-audit": (
        [
            cut("GUIDE.md", "## Phase 5: Codebase Analysis"),
            drop_line("GUIDE.md", "- [ ] Phase 5: Codebase analysis"),
            sub("GUIDE.md", "4. **Codebase Findings** - Framework/bundler detected, optimization opportunities (omit if no codebase access)", "4. **Codebase Findings** - The file and line behind each finding (omit if no codebase access)"),
        ],
        "Phase 5, a list of bundler file names, is removed.",
    ),
    "chrome-extensions": (
        [
            cut("GUIDE.md", "## Output Checklist"),
            rx("GUIDE.md", r"(?s)#### 5\. Always use async/await — never `\.then\(\)` chains\n\n.*?For `runtime\.onMessage` listeners that do async work:\n", "#### 5. Return `true` from an `onMessage` listener that answers later\n"),
            sub("GUIDE.md", "Every time you touch a Chrome extension project in a way that affects its store presence,\nupdate (or create) `CHROMEWEBSTORE.md` in the project root.", "When the user publishes the extension or asks for its store listing, create or update\n`CHROMEWEBSTORE.md` in the project root."),
            cut("GUIDE.md", "#### When to create CHROMEWEBSTORE.md"),
            sub("GUIDE.md", "Update it whenever:\n", "If the project already has the file, update it on:\n"),
            sub("GUIDE.md", "use the `modern-web-guidance` skill.", "see `../modern-web-guidance/GUIDE.md`."),
        ],
        "The closing checklist, which repeats the rules, and the style rule about `async`/`await` are removed. `CHROMEWEBSTORE.md` is written on request only.",
    ),
    "animate-expo": (
        [cut("GUIDE.md", "## Tone"), sub("GUIDE.md", "You are a senior mobile engineer building the animation yourself. Make the call", "Make the call")],
        "The role play and the notes on tone are removed.",
    ),
    "animation-performance": (
        [rx("GUIDE.md", r"You are a design engineer who has shipped [^\n]*? bite in production\. You know the developer's", "The developer's")],
        "The role play is removed.",
    ),
    "mobile-native": (
        [
            cut("GUIDE.md", "## Tone"),
            rx("GUIDE.md", r"You are a senior design engineer who has shipped [^\n]*? every item below\. You know that a desktop", "A desktop"),
            sub("GUIDE.md", "is not a phone. You know that most", "is not a phone. Most"),
        ],
        "The role play and the notes on tone are removed.",
    ),
    "remove-animations": (
        [cut("GUIDE.md", "## Tone"), sub("GUIDE.md", "You are a senior design engineer whose defining trait is **restraint**. The premise", "The premise")],
        "The role play and the notes on tone are removed.",
    ),
    "break-ui": (
        [
            cut("GUIDE.md", "## Tone"),
            sub("GUIDE.md", "You are the most annoying real user this component will ever meet. Your name is Aleksandra Wiśniewska-Kowalczyk, your colleague's email is", "The user this component must survive is called Aleksandra Wiśniewska-Kowalczyk. Their colleague's email is"),
            sub("GUIDE.md", "your intern is called Jo, and your workspace has 1,284 members.", "their intern is called Jo, and their workspace has 1,284 members."),
        ],
        "The role play and the notes on tone are removed.",
    ),
    "choreograph": (
        [
            cut("GUIDE.md", "## Tone"),
            sub("GUIDE.md", "3. **Uniform stagger is forbidden.** If every item", "3. **No uniform stagger over more than three items.** The two or three chunks of an entrance (title, text, actions) can share the fixed `100ms` step of `better-motion`. Past that, if every item"),
            sub("GUIDE.md", "- **Scale the bounce by size.** Smaller elements", "- **Bounce is `0` unless the design already uses it.** `better-motion` sets that default, and `gestures` allows a small bounce only at the end of a drag. Where a design does bounce, scale it by size: smaller elements"),
        ],
        "The notes on tone are removed. The rules on stagger and bounce now say how they fit with `better-motion` and `gestures`.",
    ),
    # motion
    "gsap-plugins": (
        [drop_paragraph("GUIDE.md", "**Related skills:**"), sub("GUIDE.md", "Basic usage is covered in gsap-core; register when using:", "Register it when using:")],
        "Names of skills that are not copied are removed.",
    ),
    "gsap-react": ([drop_paragraph("GUIDE.md", "**Related skills:**")], "Names of skills that are not copied are removed."),
    "gsap-scrolltrigger": (
        [
            drop_paragraph("GUIDE.md", "**Related skills:**"),
            drop_line("GUIDE.md", "- ❌ Forget to call **ScrollTrigger.refresh()**"),
            drop_line("GUIDE.md", "- ❌ Forget to **gsap.registerPlugin"),
            drop_line("GUIDE.md", "- ❌ Use **scrub** and **toggleActions**"),
            drop_line("GUIDE.md", "- ❌ Use an ease other than"),
            drop_line("GUIDE.md", "- ❌ Create ScrollTriggers in random"),
            drop_line("GUIDE.md", "- ❌ Leave **markers"),
            drop_line("GUIDE.md", "- ❌ Forget **refresh()**"),
        ],
        "Names of skills that are not copied are removed, and so are the lines of the last list that repeat the one before it.",
    ),
    "manim-video": (
        [
            rm("README.md"),
            cut("GUIDE.md", "### Per-Scene Variation"),
            cut("GUIDE.md", "## Creative Divergence (use only when user requests experimental/creative/unique output)"),
            drop_paragraph("GUIDE.md", "**First-render excellence is non-negotiable.**"),
        ],
        "The README, the brainstorming techniques, and a section on varying every scene that contradicts the shared visual language are removed.",
    ),
    "p5js": (
        [
            rm("README.md"),
            cut("GUIDE.md", "## Creative Standard"),
            cut("GUIDE.md", "### Per-Project Variation Rules"),
            cut("GUIDE.md", "### Project-Specific Invention"),
            cut("GUIDE.md", "### Agent Workflow"),
            cut("GUIDE.md", "## Creative Divergence (use only when user requests experimental/creative/unique output)"),
            sub("GUIDE.md", "- Y-axis is inverted (positive Y goes up in WEBGL, down in P2D)", "- Positive Y still goes down, as in P2D; positive Z comes toward the viewer"),
            sub("references/webgl-and-3d.md", "// Y-axis points UP (opposite of 2D mode)", "// Y-axis points DOWN, as in 2D mode"),
        ],
        "The README and the sections on creative attitude are removed. The direction of the Y axis in WEBGL mode is corrected against the p5.js documentation.",
    ),
    "photographing-software": (
        [
            sub("GUIDE.md", "`device-frames` skill ([ui-skills.com/skills/ibelick/device-frames](https://www.ui-skills.com/skills/ibelick/device-frames));", "`device-frames` guide (`../device-frames/GUIDE.md`);"),
            sub("GUIDE.md", "[device-frames](https://www.ui-skills.com/skills/ibelick/device-frames)", "`../device-frames/GUIDE.md`"),
        ],
        "Links to the site of the skills point to the copies here.",
    ),
    "filming-software": (
        [
            sub("GUIDE.md", "([ui-skills.com/skills/ibelick/photographing-software](https://www.ui-skills.com/skills/ibelick/photographing-software))", "(`../photographing-software/GUIDE.md`)"),
            sub("GUIDE.md", "([ui-skills.com/skills/ibelick/device-frames](https://www.ui-skills.com/skills/ibelick/device-frames))", "(`../device-frames/GUIDE.md`)"),
        ],
        "Links to the site of the skills point to the copies here.",
    ),
    "ascii-art": (
        [rm("README.md"), sub("GUIDE.md", "- **Deliver** the MP4 to `~/Downloads/` plus the live HTML, and open both. Don't", "- **Deliver** the MP4 and the live HTML next to the project. Don't")],
        "The README is not copied, and the result stays in the project instead of `~/Downloads/`.",
    ),
    # ml
    "pymc-modeling": (
        [
            cut("GUIDE.md", "## Choose the primary task"),
            rx("GUIDE.md", r"For `pymc-extras` tasks \([^\n]*\n[^\n]*\nuse the dedicated `pymc-extras` skill when installed\.\n\n", "`pymc-extras` (marginalization, Pathfinder, INLA, state-space models, `ModelBuilder`) is not covered here: read its own documentation.\n\n"),
            sub("GUIDE.md", "\n  1.0 DataTree workflows. For pymc-extras extensions, use pymc-extras.", "\n  1.0 DataTree workflows."),
        ],
        "The routing between skills that are not copied is removed.",
    ),
    "statistical-analysis": (
        [
            cut("GUIDE.md", "## When to Use This Skill"),
            cut("GUIDE.md", "### Quick Reference: Common Effect Sizes"),
            cut("GUIDE.md", "### Example Report Templates"),
            cut("GUIDE.md", "## Bayesian Statistics"),
            cut("GUIDE.md", "## Bundled Resources"),
        ],
        "The sample reports, the table of conventional effect sizes, and the lists that repeat the links are removed.",
    ),
    # security
    "wrdn-authz": (
        [
            ENGINEER,
            sub("GUIDE.md", "serializers, non-Sentry Django code", "serializers"),
            rx("GUIDE.md", r" Sentry-specific shape: endpoint does [^\n]*?`self\.get_projects\([^`]*`\.", ""),
            sub("GUIDE.md", "function returns truthy or `None` on unknown roles; missing `else`/final `return False`; exception branch returns success", "function returns a truthy value on unknown roles; the last `return` allows; exception branch returns success"),
            sub("GUIDE.md", " (Sentry's `org:ci`)", ""),
            sub("GUIDE.md", " Sentry commits `b4aeabc03de` and `7a009be6b1c` are this class.", ""),
            sub("GUIDE.md", " Sentry notification-actions fix (commit `b9ea4f87297`) is this shape.", ""),
            rx("GUIDE.md", r"    # No final return\. Returns None on any other role string\.\n    # If the caller does [^\n]*\n    # but if the caller logs [^\n]*\n", "    if user.role in (\"viewer\", \"guest\"):\n        return False\n    return True   # Any role added later, or misspelled, can edit.\n"),
            sub("references/django.md", "serializers, or permissions outside the Sentry/getsentry codebases.", "serializers, or permissions."),
        ],
        f"{NO_ROLE} Shapes that only exist in Sentry's code are removed. The Python example of a check that fails open returned `None`, which denies; it now allows.",
    ),
    "wrdn-data-exfil": (
        [
            ENGINEER,
            sub("GUIDE.md", "lxml before CVE-2024-6508 resolves entities by default", "lxml before 5.0 resolves external entities by default, and its `iterparse()` and `ETCompatXMLParser` do until 6.1.0 (CVE-2026-41066)"),
            sub("GUIDE.md", "- Python stdlib `xml.etree`, `xml.sax`, `xml.dom.minidom` on untrusted XML (defaults resolve entities).", "- Python stdlib `xml.etree`, `xml.sax`, `xml.dom.minidom` do not fetch external entities, so they are not an XXE sink. The risk there is entity expansion (DoS) with Expat before 2.7.2."),
            sub("GUIDE.md", "- `lxml.etree.fromstring(user_xml)` without `resolve_entities=False` / `no_network=True` (CVE-2024-6508 family).", "- `lxml` on untrusted XML without `resolve_entities=False`: any parser before 5.0, `iterparse()` and `ETCompatXMLParser` before 6.1.0 (CVE-2026-41066), external parameter entities before 6.1.3."),
            drop_line("GUIDE.md", "10. **Sentry callers that go through"),
            sub("GUIDE.md", "11. **Prisma tagged-template", "10. **Prisma tagged-template"),
            sub("GUIDE.md", "12. **Principal-derived IDs**", "11. **Principal-derived IDs**"),
            rx("GUIDE.md", r"(?s)\*\*Python - safe \(Sentry-style\):\*\*\n```python\n.*?```", "**Python - safe:** resolve once, check every address, connect to the checked one, follow no redirect.\n" + SAFE_FETCH),
            rx("GUIDE.md", r"(?s)\*\*TypeScript - safe:\*\*\n```ts\nconst parsed = new URL\(userUrl\);\n.*?```", "**TypeScript - safe:** an exact allowlist of hosts and `redirect: 'manual'`. If any host is allowed, a `lookup()` followed by `fetch(url)` is not enough: each one resolves the name again. Check the address inside the `lookup` of the agent that connects, and check IP literals separately, because they skip `lookup`. See `references/ssrf.md`.\n```ts\nconst parsed = new URL(userUrl);\nif (parsed.protocol !== 'https:' || !ALLOWED_HOSTS.has(parsed.hostname)) throw new Error('disallowed');\nconst resp = await fetch(parsed, { redirect: 'manual' });\n```"),
            rx("GUIDE.md", r"(?s)### Pattern: XXE file read\n\n\*\*Python - bad:\*\*\n```python\n.*?```\n\n\*\*Python - safe:\*\*\n```python\n.*?```", "### Pattern: XXE file read\n\n**Python - bad (lxml before 6.1.0):**\n```python\nfrom lxml import etree\nfor event, node in etree.iterparse(request.stream):   # Reads file:// entities.\n    ...\n```\n\n**Python - safe:**\n```python\nfor event, node in etree.iterparse(request.stream, resolve_entities=False, no_network=True, load_dtd=False):\n    ...\n```"),
            sub("references/ssrf.md", "\nSentry's `safe_urlopen` / `safe_create_connection` does all of this.\n", ""),
            rx("references/ssrf.md", r"(?s)### Python \(Sentry\)\n\n```python\n.*?```\n\n### Python \(non-Sentry\)\n\n```python\n.*?```\n\nDNS rebinding still beats this[^\n]*\n", "### Python\n\nUse `fetch_public` from the SSRF pattern in `GUIDE.md`. It refuses decimal, hexadecimal and IPv4-mapped forms of a private address, because it checks what the name resolves to and not the text.\n"),
            sub("references/ssrf.md", "  // Connect to the address that was checked (an agent whose lookup returns it).\n", "  // Connect to the address that was checked (an agent whose lookup returns it).\n  // An IP literal in the URL skips that lookup: check it separately.\n"),
            drop_line("references/ssrf.md", "- **Sentry callers that go through"),
            rx("references/ssrf.md", r"# Sentry: canonical safe helpers\n[^\n]*\n\n", ""),
            sub("references/django.md", " Sentry's `src/sentry/utils/zip.py` has `safe_extract_zip`; non-Sentry projects need their own.", ""),
            sub("references/data-leakage.md", "### Sentry-specific (ironic)", "### Error reporters"),
            rx("references/data-leakage.md", r"When the application uses Sentry for error reporting, PII filtering is Sentry's config responsibility\. Still, sending a request body directly through `([^`]*)` leaks the body to Sentry\.", "Sending a request body through a call such as `capture_exception(context={\"body\": body})` leaks the body to the error reporter, whatever its own PII filter does."),
            sub("references/xxe.md", "### Unsafe stdlib defaults", "### Standard library"),
            sub("references/xxe.md", "tree = ET.fromstring(user_xml)     # Expands entities by default.", "tree = ET.fromstring(user_xml)"),
            sub("references/xxe.md", "doc = xml.dom.minidom.parseString(user_xml)\n```\n", "doc = xml.dom.minidom.parseString(user_xml)\n```\n\nThese parsers do not fetch external entities, so they do not read files or make requests. They do expand internal entities: with Expat before 2.7.2 (`pyexpat.EXPAT_VERSION`) a small document can exhaust memory. Report that as DoS, not as XXE.\n"),
            sub("references/xxe.md", "`defusedxml` drops in as a replacement. Always.", "`defusedxml` drops in as a replacement and refuses entity declarations and external references. It refuses a bare DTD only with `forbid_dtd=True`."),
            sub("references/xxe.md", "# Rejects entities, doctypes, XInclude.", "# Raises on an entity declaration."),
            sub("references/xxe.md", "parser = etree.XMLParser()           # Defaults allow local entities (CVE-2024-6508 family).\ntree = etree.fromstring(user_xml, parser)\n", "parser = etree.XMLParser()           # The default depends on the version: see below.\ntree = etree.fromstring(user_xml, parser)\n"),
            sub("references/xxe.md", "tree = etree.fromstring(user_xml, parser)   # Safe.\n```\n", "tree = etree.fromstring(user_xml, parser)   # Safe in every version.\n```\n\n| lxml | Default |\n|---|---|\n| before 5.0 | External entities are resolved: a `file://` entity is read. |\n| 5.0 and later | `resolve_entities='internal'` in the normal parsers. |\n| before 6.1.0 | `iterparse()` and `ETCompatXMLParser` still resolve external entities (CVE-2026-41066). |\n| before 6.1.3 | External parameter entities are still parsed. |\n"),
            rx("references/xxe.md", r"soup = BeautifulSoup\(user_xml, \"xml\"\)[^\n]*\n[^\n]*\n```\n\nSentry uses this shape in [^\n]*\n", "soup = BeautifulSoup(user_xml, \"xml\")\n```\n\nThis builds an lxml XML parser, so the version of lxml decides.\n"),
            drop_line("references/xxe.md", "- **CVE-2024-6508 — lxml**"),
            drop_line("references/xxe.md", "- **CVE-2013-1664 / CVE-2013-1665**"),
            sub("references/xxe.md", "## Canonical Incidents\n\n", "## Canonical Incidents\n\n- **CVE-2026-41066 — lxml**: `iterparse()` and `ETCompatXMLParser` resolved external entities until 6.1.0.\n"),
            sub("references/xxe.md", "Python stdlib: no. `lxml`: no (unless `resolve_entities=False`).", "Python stdlib: yes for XXE, no for entity expansion on an old Expat. `lxml`: by version, see the table."),
            drop_line("references/xxe.md", "- `BeautifulSoup(text, \"xml\")` in Sentry's use"),
            sub("references/xxe.md", "1. New `xml.etree.*`, `xml.sax.*`, `xml.dom.*` (stdlib, unsafe defaults).\n2. New `lxml.etree.fromstring(x, parser)` where parser lacks `resolve_entities=False`.", "1. New `lxml` parse without `resolve_entities=False` while the project allows a version from the table.\n2. New `iterparse()` or `ETCompatXMLParser` on untrusted input."),
            sub("references/xxe.md", "# Python stdlib XML (candidates for defusedxml migration)", "# Python stdlib XML (entity expansion only)"),
        ],
        f"{NO_ROLE} Helpers that only exist in Sentry's code are replaced by a Python example that connects to the address it checked. The XXE facts about the Python standard library and lxml are corrected against their documentation, and a CVE of another product is removed.",
    ),
    "wrdn-code-execution": (
        [
            ENGINEER,
            sub("GUIDE.md", " Sentry does this in `arroyo`, `buffer/redis`, `gzippeddict`.", ""),
            sub("references/deserialization.md", " Sentry does this in `arroyo`, `buffer/redis`, `gzippeddict`, `nodestore`. See `references/sentry.md`.", ""),
            sub("references/eval.md", " Sentry's `src/sentry/runner/commands/run.py` uses `eval(args)` as a CLI-only interface.", ""),
        ],
        f"{NO_ROLE} References to files of Sentry's own code are removed.",
    ),
    "wrdn-pii": (
        [
            ENGINEER, rm("SOURCES.md"),
            sub("GUIDE.md", "`user.email`, `sentry.user.ip`, or serializer", "`user.email`, or serializer"),
            sub("GUIDE.md", "3. **Sentry events intentionally model PII fields.**", "3. **Schemas of error reporters model PII fields on purpose.**"),
        ],
        f"{NO_ROLE} `SOURCES.md`, the log of how the skill was written, is not copied.",
    ),
    "wrdn-dos-review": (
        [
            sub("GUIDE.md", "You are a denial-of-service and resource-safety reviewer for code that parses", "A denial-of-service and resource-safety review of code that parses"),
            sub("GUIDE.md", "that is the `security-review` skill's job; report it there.", "that belongs to the other guides of this pack."),
        ],
        f"{NO_ROLE} The name of a skill that is not copied is replaced.",
    ),
    "wrdn-gha-workflows": (
        [
            ENGINEER, rm("SOURCES.md"),
            sub("GUIDE.md", "You need examples, false-positive controls, sample Warden config, or eval prompts", "You need worked cases, positive and negative, to calibrate a finding"),
            sub("references/examples-and-usage.md", "# Examples and Usage\n\nThis file captures sample Warden configuration, trigger-quality checks, and lightweight eval prompts for `wrdn-gha-workflows`.\n\n", "# Worked cases\n\nEach case says what the workflow does and what the review should conclude.\n\n"),
            cut("references/examples-and-usage.md", "## Sample Warden Config"),
            cut("references/examples-and-usage.md", "## Should Trigger"),
            cut("references/examples-and-usage.md", "## Should Not Trigger"),
            sub("references/examples-and-usage.md", "## Lightweight Eval Prompts\n\nUse these prompts against small fixture repos or targeted diffs.\n\n", ""),
        ],
        f"{NO_ROLE} `SOURCES.md` and the configuration of the Warden tool are not copied; its worked cases stay.",
    ),
    "supabase-postgres-best-practices": (
        [rm("CHANGELOG.md"), rm("references/_contributing.md"), rm("references/_template.md")],
        "The changelog and two files for contributors are not copied.",
    ),
    "security-best-practices": (
        [write("GUIDE.md", SECURITY_HEAD)],
        "`GUIDE.md` is rewritten as an index of the ten references, with the notes on TLS, cookies and HSTS. The original describes a general review workflow.",
    ),
    # oh-my-hermes: its references speak of a runtime that plans and never runs anything
    "git-workflow": (
        [
            sub("references/git-repair-method.md", " OMH runs no git command: every command below is one the user or the executor runs, and the plan records only what its output showed.", ""),
            sub("references/git-repair-method.md", "Whether the value must also leave the repository, and how, belongs to `omh-security-event-response` (its containment order decides; GitHub's own procedure uses", "Whether the value must also leave the repository is the user's call (GitHub's own procedure uses"),
        ],
        "",
    ),
    "native-debugging": (
        [
            sub("references/native-debug-loop.md", " OMH executes nothing: every command, breakpoint, and read below is something the executor performs and reports back.", ""),
            sub("references/native-debug-loop.md", "Run the session the way the executor can reach it. Hermes has no built-in debug-adapter client, so the default is a scripted debugger run in the terminal:", "The default is a scripted debugger run in the terminal:"),
            sub("references/native-debug-loop.md", "No upstream text is reproduced -- the\nwording, the artifact vocabulary, and the `prepared_not_observed` claim\nboundary are OMH's own, and OMH keeps its no-execution boundary: every command\nbelow is something the executor runs, never OMH.", "No upstream text is reproduced."),
        ],
        "",
    ),
    "rust": (
        [
            sub("references/ub-escalation.md", "OMH runs neither Miri nor a sanitizer. Every command below is one the executor runs and reports.\n\n", ""),
            sub("references/ub-escalation.md", "If the executor cannot run Miri", "If Miri cannot run here"),
            sub("references/ub-escalation.md", "Miri cannot run here or the needed sanitizer, the change", "Miri or the needed sanitizer cannot run, the change"),
            sub("references/ub-escalation.md", "No upstream text is reproduced -- the wording,\nthe artifact vocabulary, and the `prepared_not_observed` claim boundary are\nOMH's own.", "No upstream text is reproduced."),
            sub("references/rust-discipline.md", "OMH runs no toolchain. Every command below is one the executor runs and reports.\n\n", ""),
            sub("references/rust-discipline.md", "No upstream text is reproduced -- the wording,\nthe artifact vocabulary, and the `prepared_not_observed` claim boundary are\nOMH's own.", "No upstream text is reproduced."),
        ],
        "",
    ),
    "geospatial-analysis": ([rm("references/procedure.md")], "`references/procedure.md`, a bilingual form that repeats the other files, is not copied."),
    "sprite-forge": (
        [
            rm("references/procedure.md"),
            sub("references/execution-and-qa.md", " Skill loading\nand resource materialization only read inert text; OMH generates no images.", ""),
            sub("references/execution-and-qa.md", " Use `omh-visual-qa` when the\n  frames must be checked inside a rendered game scene.", " Check the\n  frames inside a rendered game scene too."),
        ],
        "`references/procedure.md`, a bilingual form that repeats the other files, is not copied.",
    ),
    "backend": (
        [
            sub("references/service-contract.md", "Everything here is prepared guidance. OMH starts no server, calls no endpoint, and runs no test. A written contract", "A written contract"),
            sub("references/service-contract.md", "is a `omh-relational-db` question; name it in the handoff.", "is covered in `../relational-db/GUIDE.md`."),
            sub("references/service-contract.md", "belong to the `omh-relational-db` workflow and its engine lock tables.", "are in `../relational-db/references/engine-lock-tables.md`."),
            sub("references/service-contract.md", "plus the `omh-rust` workflow for the ownership and error contract", "plus the `rust` guide of the `mstack` pack for ownership and errors"),
            sub("references/service-contract.md", "Generators and validators that read the artifact are something the executor runs; OMH prepares the contract and runs neither.\n\n", ""),
            sub("references/service-contract.md", " No upstream text is reproduced; the wording and the `prepared_not_observed` boundary are OMH's own.", " No upstream text is reproduced."),
            sub("references/inbound-and-async.md", "Everything here is prepared guidance. OMH receives no webhook, reads no queue, and opens no connection.\n\n", ""),
            sub("references/inbound-and-async.md", "each stays `not_observed` until the executor reports the observation.", "none is true until it is observed."),
        ],
        "",
    ),
    "relational-db": (
        [sub("references/engine-lock-tables.md", " OMH never connects to a database: every statement, plan, and lock wait below is something the executor or operator runs and reports back.", "")],
        "",
    ),
    "iac-change": (
        [sub("references/iac-change-method.md", " OMH prepares; the operator or the executor runs every command, and each step is `prepared` until its output is observed.", " A step is done when its output shows it.")],
        "",
    ),
    "data-pipelines": (
        [sub("references/pipeline-method.md", " OMH prepares; the operator or the executor runs every job, query and check, and each step is `prepared` until its output is observed.", " A step is done when its output shows it.")],
        "",
    ),
    "release-cut": (
        [sub("references/release-and-rollback-method.md", " OMH prepares; the host, CI, or an operator tags, publishes, deploys, and rolls back, and each step is `prepared` until its output is observed.", " A step is done when its output shows it.")],
        "",
    ),
    "mobile-release": (
        [sub("references/mobile-release-method.md", " OMH prepares; the operator or CI builds, signs, uploads and submits, and each step is `prepared` until the store console or crash reporting shows it.", " A step is done when the store console or crash reporting shows it.")],
        "",
    ),
    "model-compression": (
        [
            sub("references/compression-method.md", " OMH prepares; the operator runs every command and eval, and each step stays `prepared` until its output is observed.", " A step is done when its output shows it."),
            sub("references/compression-method.md", "is `omh-inference-serving`; this skill", "is in `../inference-serving/GUIDE.md`; this guide"),
        ],
        "",
    ),
    "inference-serving": (
        [
            sub("references/serving-runbooks.md", " Every command here is\nprepared context: it counts only when its exit status and output are observed.", " A command counts\nonly when its exit status and output are observed."),
            sub("references/serving-runbooks.md", "An engine choice, runbook, or flag plan is prepared_not_observed; deployment\nexists", "A deployment\nexists"),
            sub("references/serving-bench.md", "A benchmark plan is prepared_not_observed; only saved result files from\nobserved runs", "Only saved result files from\nobserved runs"),
            sub("toolkit/README.md", "companion script for `omh-inference-serving`.", "script."),
        ],
        "",
    ),
    "data-share-review": (
        [
            sub("references/data-share-method.md", " OMH prepares; the scan runs where the user or the session's tools run, and the file's verdict stays `not_observed` until its scan counts are observed.", " The file has no verdict until its scan counts are observed."),
            sub("references/data-share-method.md", " The lawful-basis question stays with `omh-legal-compliance-review`.", " The lawful basis is a question for the user's legal team."),
            cut("references/data-share-method.md", "## 6. What Hermes redacts on its own"),
            sub("toolkit/README.md", "companion script for `omh-data-share-review`.", "script."),
        ],
        "The section on what the Hermes agent redacts by itself is removed.",
    ),
    "show-reel": (
        [
            rm("references/procedure.md"),
            sub("references/renderer-adapter.md", "and an OMH capture adapter", "and a capture adapter"),
            rx("references/renderer-adapter.md", r" \(`skill_dir` on native Hermes\); portable\nhosts use their own base directory and ordinary file tools\. No companion import,\nprocess, socket, dependency setup or font download occurs during OMH discovery,\nprojection, installation, update, routing or doctor\.", "."),
            sub("references/renderer-adapter.md", "These flags are the companion's tested adapter, not a new OMH command. Initialization", "Initialization"),
            sub("references/genres.md", "documented by Hermes' optional `hyperframes` skill", "with its own documentation"),
            rx("references/genres.md", r"(?s)- A math proof, equation or algorithm animation: Hermes' `manim-video` skill\n.*\Z", "- A math proof, equation or algorithm animation: `../manim-video/GUIDE.md`.\n- Existing footage converted to ASCII art: `../ascii-art/GUIDE.md`.\n- Trimming, converting or burning in captions: plain ffmpeg.\n- An animation inside an app's own UI: the `design` skill.\n"),
            sub("references/render-qa-delivery.md", "and a spend\ngoes through `omh-spend-gate`'s card and typed yes first.", "and a spend\nneeds its cost named and a yes first."),
            sub("references/motion-techniques.md", " Helpers are source the scene calls, not scripts OMH executes.", " Helpers are source the scene calls."),
            sub("references/launch-film.md", " OMH\nwording; no footage", " No footage"),
            sub("references/storyboard-and-evidence.md", "with the selected host tool; OMH catalog data never launches\nan executor.", "with the selected host tool."),
            sub("references/brief-and-locales.md", "These are authored artifact fields, not executable schemas or new OMH RPCs.\n", ""),
            rx("references/brief-and-locales.md", r"(?s)\nCLI language is independent: English by default, explicit `--language` or `OMH_LANG`\n.*?natural-language routing coverage\.\n", ""),
            sub("references/audio-production.md", "so it goes through `omh-spend-gate` before\nit runs: show", "so before\nit runs show"),
            sub("references/craft-brief.md", " Run them only after `omh-spend-gate`'s card, which names how many calls, with a spend-only cap set in calls, and the person's typed yes to that card.", " " + SPEND),
            rx("references/craft-brief.md", r"> OMH note: these figures are a rough planning guide, not a quote\.[^\n]*", "> Note: these figures are a rough planning guide, not a quote. " + SPEND),
            sub("references/craft-story.md", " Run it only after `omh-spend-gate`'s card, which names the calls and what each sends, with a spend-only cap set in calls, and the person's typed yes to that card.", " " + SPEND),
            sub("references/craft-workflow.md", "; run each only after `omh-spend-gate`'s card and their typed yes.", ". " + SPEND, 2),
            sub("references/craft-images.md", " Run it only after `omh-spend-gate`'s card, which names how many images and the plan they draw on, and the person's typed yes to that card.", " " + SPEND, 2),
            sub("references/craft-audio.md", " Run it only after `omh-spend-gate`'s card, which names the lines, voice and model, or the job and its length, with the expected credits from ElevenLabs' own price for that model, and the person's typed yes to that card.", " " + SPEND, None),
            sub("references/craft-workflow.md", "In OMH the content language comes from", "Here the content language comes from"),
            sub("references/craft-workflow.md", "are not defaults in OMH.", "are not defaults here."),
            sub("references/craft-workflow.md", "> OMH overrides, which win", "> Overrides, which win"),
            every(r"inline OMH notes mark where OMH policy overrides an upstream default", "inline notes mark where this copy overrides an upstream default"),
            every(r"> OMH note:", "> Note:"),
            sub("toolkit/README.md", "This is executable **companion data**, not an OMH renderer command. Catalog,\ninstall, update, routing and doctor only materialize/read its declared UTF-8\nbytes. They never import/run these scripts or install production tools.\n\n", ""),
            sub("toolkit/README.md", " They are package data like everything here: OMH core never imports or\nruns them, and nothing runs them on install, update or routing. They run only\nwhen you invoke them, with your own credentials:", " They run only\nwhen you invoke them, with your own credentials:"),
        ],
        "`references/procedure.md`, a bilingual form that repeats the other files, is not copied.",
    ),
}
OMH_CLEAN = "Sentences about the oh-my-hermes runtime and names of its other skills are removed or replaced by the guide that does that job here."
for _name, (_edits, _note) in REVIEW.items():
    _clone, _folder, _before, _changed = SKILLS[_name]
    if _clone == "omh/repo":
        _note = f"{OMH_CLEAN} {_note}".strip()
    SKILLS[_name] = (_clone, _folder, [*_before, *_edits], f"{_changed} {_note}".strip())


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
    if kind == "cut":
        path.write_text(without_section(path, text, edit[2]), encoding="utf-8")
        return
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


def without_section(path, text, heading):
    """The text without one section. A `#` line inside a code fence is not a heading."""
    lines = text.splitlines(keepends=True)
    fence, heads = "", []
    for i, line in enumerate(lines):
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if mark and not fence:
            fence = mark.group(1)
        elif mark and mark.group(1).startswith(fence) and not line.strip().strip(fence[0]):
            fence = ""
        elif not fence and re.match(r"#{1,6} ", line):
            heads.append(i)
    at = [i for i in heads if lines[i].rstrip("\n") == heading]
    if len(at) != 1:
        sys.exit(f"{path}: section {heading!r} found {len(at)} times")
    level = len(heading) - len(heading.lstrip("#"))
    after = [i for i in heads if i > at[0] and len(lines[i]) - len(lines[i].lstrip("#")) <= level]
    end = after[0] if after else len(lines)
    return "".join(lines[: at[0]] + lines[end:]).rstrip("\n") + "\n"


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
