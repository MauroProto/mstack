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
    "mstack": ["playwright-cli", "obsidian-markdown", "obsidian-bases", "obsidian-cli", "git-workflow"],
    "architect": ["supabase", "ai-sdk", "workers-best-practices", "wrangler", "durable-objects", "error-discovery", "eval-audit", "write-judge-prompt", "validate-evaluator", "evaluate-rag", "backend", "relational-db", "iac-change"],
    "design": ["shadcn", "vercel-react-view-transitions", "animate-expo", "better-ui", "better-accessibility", "gestures", "mobile-native", "break-ui", "learn-taste", "visual-verify", "jury", "unslop-ui"],
    "motion": ["gsap-plugins", "gsap-react", "gsap-scrolltrigger", "device-frames", "photographing-software", "filming-software", "show-reel"],
    "learn": ["teach"],
    "ml": ["backtesting-configuration", "analyze-memory-snapshot", "trl-training", "inference-serving"],
    "games": ["sprite-forge"],
    "plan": ["release-cut", "mobile-release"],
    "security": ["wrdn-code-execution", "wrdn-gha-workflows", "security-best-practices", "data-share-review"],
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
    "review6/greensock_gsap-skills": ("greensock/gsap-skills", "MIT", "LICENSE"),
    "x/repos/obsidianmd_obsidian-skills": ("obsidianmd/obsidian-skills", "MIT", "LICENSE"),
    "x/repos/microsoft_playwright-cli": ("microsoft/playwright-cli", "Apache-2.0", "LICENSE"),
    "review3/emilkowalski_skill": ("emilkowalski/skill", "MIT", "LICENSE"),
    "tech-src/ai-evals-course_evals-skills": ("ai-evals-course/evals-skills", "Apache-2.0", "LICENSE"),
    "review4/jakubkrehel_skills": ("jakubkrehel/skills", "MIT", "LICENSE"),
    "review4/OutThisLife_brooklyn-skills": ("OutThisLife/brooklyn-skills", "MIT", "LICENSE"),
    "review/mattpocock_skills": ("mattpocock/skills", "MIT", "LICENSE"),
    "review4/juliobsz_skills": ("juliobsz/skills", "MIT", "LICENSE"),
    "review5/getsentry_warden-skills": ("getsentry/warden-skills", "MIT", "LICENSE"),
    "sec/openai_skills": ("openai/skills", "Apache-2.0", "skills/.curated/security-best-practices/LICENSE.txt"),
    "ml/repos/skforecast_skforecast": ("skforecast/skforecast", "BSD-3-Clause", "LICENSE"),
    "ml/repos/meta-pytorch_skills": ("meta-pytorch/skills", "BSD-3-Clause", "LICENSE"),
    "ml/repos/huggingface_trl": ("huggingface/trl", "Apache-2.0", "LICENSE"),
    "omh/repo": ("rlaope/oh-my-hermes", "MIT", "LICENSE"),
    "review7/una_unslop-ui": ("una/unslop-ui", "MIT", "LICENSE"),
}
# clone folder -> NOTICE file that an Apache-2.0 source ships and a copy must keep
NOTICES = {}


def sub(path, old, new, count=1):
    """Exact replacement. count=None replaces every occurrence (at least one)."""
    return ("sub", path, old, new, count)


def rm(path):
    """Leave one file out of the copy."""
    return ("rm", path)


def rm_glob(glob):
    """Leave every file that matches the glob out of the copy; at least one must match."""
    return ("rmglob", glob)


def write(path, text):
    """Replace a whole file with text written for mstack."""
    return ("write", path, text)


def every(pattern, new):
    """Regex replacement in every Markdown file of the copy; at least one match in total."""
    return ("every", "", pattern, new)


def rx(path, pattern, new):
    """Regex replacement that must match exactly once."""
    return ("rx", path, pattern, new)


def cut(path, heading):
    """Remove a section: from its heading line to the next heading of the same or a higher level."""
    return ("cut", path, heading)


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
    "obsidian-markdown": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/obsidian-markdown", [], ""),
    "obsidian-bases": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/obsidian-bases", [], ""),
    "obsidian-cli": ("x/repos/obsidianmd_obsidian-skills", "plugins/obsidian/skills/obsidian-cli", [], ""),
    "playwright-cli": (
        "x/repos/microsoft_playwright-cli",
        "skills/playwright-cli",
        [sub("GUIDE.md", "allowed-tools: Bash(playwright-cli:*) Bash(npx playwright:*) Bash(npx --no-install playwright:*)\n", "")],
        "The pre-approved tool list is removed.",
    ),
    "animate-expo": (
        "review3/emilkowalski_skill",
        "skills/animate-expo",
        [
            rx("GUIDE.md", GREETING, ""),
            sub("GUIDE.md", " For web animation use `animate`.", ""),
            sub("RECIPES.md", "per step 1 in SKILL.md", "per step 1 in GUIDE.md"),
        ],
        "The fixed opening reply is removed. " + NO_STRAY_NAMES,
    ),
    **{
        name: ("tech-src/ai-evals-course_evals-skills", f"skills/{name}", [], "")
        for name in ("error-discovery", "eval-audit", "write-judge-prompt", "validate-evaluator", "evaluate-rag")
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


ROOT_VAR = "${CLAUDE_SKILL_ROOT}/"

SKILLS.update({
    "wrdn-code-execution": (
        "review5/getsentry_warden-skills", "skills/wrdn-code-execution",
        [
            rm("references/sentry.md"),
            sub("GUIDE.md", ROOT_VAR, "", None),
            rx("GUIDE.md", r"\| Sentry core: [^\n]*\n", ""),
        ],
        "The reference file for Sentry's own codebase and the row that points to it are removed. The `${CLAUDE_SKILL_ROOT}` prefix is removed from the paths.",
    ),
    "wrdn-gha-workflows": ("review5/getsentry_warden-skills", "skills/wrdn-gha-workflows", [rm("SPEC.md")], "The maintainers' spec is not copied."),
})

J = "review4/jakubkrehel_skills"
E = "review3/emilkowalski_skill"
UI = "x/repos/ibelick_ui-skills"
NO_GREETING = "The fixed opening reply is removed."
for _name in ("better-ui", "better-accessibility"):
    SKILLS[_name] = (J, f"skills/{_name}", [], "")
for _name in ("gestures", "learn-taste"):
    SKILLS[_name] = (E, f"skills/{_name}", [], "")
SKILLS.update({
    "gestures": (
        E, "skills/gestures",
        [
            sub("GUIDE.md", " When unsure, read `../pick-ui-library/SKILL.md`.", ""),
            sub("GUIDE.md", "first, then use the `animation-performance` skill.", "first, then profile it."),
        ],
        "Pointers to skills that are not in this pack are removed.",
    ),
    "break-ui": (
        E, "skills/break-ui",
        [
            rx("GUIDE.md", GREETING, ""),
            sub("GUIDE.md", " For visual design critique use emil-design-eng; for motion use review-animations.", ""),
            sub("GUIDE.md", "It does not redesign the component (that's `prototype`), critique its taste (that's `emil-design-eng`), or review its motion (that's `review-animations`).", "It does not redesign the component, critique its taste, or review its motion."),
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
            sub("GUIDE.md", " For motion itself use animate; for React Native use animate-expo.", " For React Native use animate-expo."),
            sub("GUIDE.md", "It does not design motion (that's `animate`), review motion (that's `review-animations`), or build", "It does not design or review motion, or build"),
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
    "device-frames": (UI, "skills/device-frames", [], ""),
    "photographing-software": (UI, "skills/photographing-software", [], ""),
    "filming-software": (
        UI, "skills/filming-software",
        [sub("GUIDE.md", "Film it without asking who owns it. ", "")],
        "The sentence that tells the agent to film a site without asking who owns it is removed.",
    ),
    "teach": (
        "review/mattpocock_skills", "skills/productivity/teach",
        [sub("RESOURCES-FORMAT.md", "[SKILL.md](./SKILL.md)", "[GUIDE.md](./GUIDE.md)")],
        "One link follows the renamed file.",
    ),
})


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
    "jury": (
        "review4/juliobsz_skills", "jury",
        [rm("references/quality-bar.md"), rm("references/calibration.md"), write("GUIDE.md", JURY_HEAD)],
        "Only the four scripts are copied. The YAML description is quoted. `GUIDE.md` is written for mstack: the award scoring, the rubric, the calibration, and the critic sub-agent are left out.",
    ),
    # Copied whole on purpose. What differs from the other guides is settled in the index.
    "unslop-ui": ("review7/una_unslop-ui", "skills/unslop-ui", [], ""),
})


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
    "trl-training": (
        "ml/repos/huggingface_trl", "skills/trl-training",
        [sub("GUIDE.md", "\n## GRPO: online RL\n", MASK_NOTE + "\n## GRPO: online RL\n")],
        "A paragraph is added on which tokens enter the SFT loss by default.",
    ),
    "security-best-practices": (
        "sec/openai_skills", "skills/.curated/security-best-practices",
        [rm("agents/openai.yaml")],
        "The `agents/` metadata file is not copied.",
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
- A statement against a production database goes through the `security` skill first.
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
        [
            sub("GUIDE.md", " Use `build-review-interface`.", ""),
            sub("GUIDE.md", " Use `write-code-eval`.", ""),
            sub("GUIDE.md", "Start with `error-discovery`, or `generate-synthetic-data` first if no traces exist.", "Start with `error-discovery`. If no traces exist, write varied test inputs and run them first."),
            sub("GUIDE.md", "or supplement with `generate-synthetic-data`.", "or supplement with synthetic inputs."),
            sub("GUIDE.md", "use `generate-synthetic-data` to create test inputs, run them", "write test inputs that vary the feature, the user and the scenario, run them"),
        ],
        "Names of skills that are not copied are removed, or replaced by the step they stood for.",
    ),
    "write-judge-prompt": (
        [sub("GUIDE.md", "execution tests); use\n  `write-code-eval`. To validate", "execution tests).\n  To validate")],
        "The name of a skill that is not copied is removed.",
    ),
    "validate-evaluator": (
        [sub("GUIDE.md", "test with unit tests per `write-code-eval`).", "test with unit tests).")],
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
    "better-ui": (
        [
            sub("GUIDE.md", "Text wrapping, font rendering, tabular numbers and text spacing belong to `better-typography`. ", ""),
            sub("GUIDE.md", " Grouping, section spacing, breakpoints and spatial RTL belong to `better-layout`, except directional icon mirroring. Color tokens and contrast measurement belong to `better-colors`. Transitions, enters and exits, icon swaps and every other animation belong to `better-motion`.", ""),
            sub("icons.md", "a like, with the values `better-motion` gives.", "a like: scale `0.25` to `1`, opacity `0` to `1` and blur `4px` to `0px`, over `300ms` with `cubic-bezier(0.2, 0, 0, 1)`."),
            sub("reporting.md", " `better-interface` replaces both when it orchestrates.", ""),
        ],
        "Names of skills that are not in this pack are removed. The icon cross-fade carries the values it took from one of them, `better-motion`.",
    ),
    "better-accessibility": (
        [
            rx("GUIDE.md", r"Contrast measurement and color fixes belong to `better-colors`\.[^\n]*? Animation recipes belong to `better-motion`\. ", ""),
            sub("GUIDE.md", "sticky chrome's height, a fix `better-layout` owns.", "sticky chrome's height."),
            sub("GUIDE.md", "Use `better-colors` to measure the rendered pair.", "Measure the rendered pair."),
            sub("GUIDE.md", "not `height`, and `better-layout` owns the rest of that fix.", "not `height`."),
            sub("GUIDE.md", "iOS input zoom is fixed with `better-typography`'s `16px` rule instead.", "iOS zooms into an input whose text is smaller than `16px`: fix that size instead."),
            sub("focus-and-keyboard.md", " The recipe is `better-layout`'s.", ""),
            sub("motion-and-zoom.md", " Breakpoint placement belongs to `better-layout`.", ""),
            sub("semantics-and-aria.md", 'Keeping brand names and code tokens out of auto-translation with `translate="no"` belongs to `better-typography`.', 'Keep brand names and code tokens out of auto-translation with `translate="no"`.'),
            sub("reporting.md", " `better-interface` replaces both when it orchestrates.", ""),
            sub(
                "reporting.md",
                "This domain's share of `better-interface`'s escalation triggers is `HIGH` on sight. That is a missing accessible name, a missing focus indicator and a pointer path with no keyboard path. It is also motion ignoring",
                "The escalation triggers are `HIGH` on sight: a missing accessible name, a missing focus indicator, a pointer path with no keyboard path, motion ignoring",
            ),
        ],
        "Names of skills that are not in this pack are removed, and the rules that pointed to one say what to do.",
    ),
    "animate-expo": (
        [cut("GUIDE.md", "## Tone"), sub("GUIDE.md", "You are a senior mobile engineer building the animation yourself. Make the call", "Make the call")],
        "The role play and the notes on tone are removed.",
    ),
    "mobile-native": (
        [
            cut("GUIDE.md", "## Tone"),
            rx("GUIDE.md", r"You are a senior design engineer who has shipped [^\n]*? every item below\. You know that a desktop", "A desktop"),
            sub("GUIDE.md", "is not a phone. You know that most", "is not a phone. Most"),
        ],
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
    # ml
    # security
    "wrdn-code-execution": (
        [
            ENGINEER,
            sub("GUIDE.md", " Sentry does this in `arroyo`, `buffer/redis`, `gzippeddict`.", ""),
            sub("references/deserialization.md", " Sentry does this in `arroyo`, `buffer/redis`, `gzippeddict`, `nodestore`. See `references/sentry.md`.", ""),
            sub("references/eval.md", " Sentry's `src/sentry/runner/commands/run.py` uses `eval(args)` as a CLI-only interface.", ""),
            sub("references/ssti.md", "(unless the path is user-controlled; see `references/path-traversal.md`)", "(unless the path is user-controlled)"),
            sub("references/prototype-pollution.md", "See `references/sql-injection.md` for operator-injection (`$where`, `$ne`) which is a different but co-located class.", "Operator injection (`$where`, `$ne`) is a different class."),
        ],
        f"{NO_ROLE} References to files of Sentry's own code are removed, and so are two to files that are not in this guide.",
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
            sub("references/service-contract.md", ", plus the `omh-rust` workflow for the ownership and error contract", ""),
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
    "release-cut": (
        [sub("references/release-and-rollback-method.md", " OMH prepares; the host, CI, or an operator tags, publishes, deploys, and rolls back, and each step is `prepared` until its output is observed.", " A step is done when its output shows it.")],
        "",
    ),
    "mobile-release": (
        [sub("references/mobile-release-method.md", " OMH prepares; the operator or CI builds, signs, uploads and submits, and each step is `prepared` until the store console or crash reporting shows it.", " A step is done when the store console or crash reporting shows it.")],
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
            rx("references/genres.md", r"(?s)- A math proof, equation or algorithm animation: Hermes' `manim-video` skill\n.*\Z", "- A math proof, equation or algorithm animation: Manim, with its own documentation.\n- Trimming, converting or burning in captions: plain ffmpeg.\n- An animation inside an app's own UI: the `design` skill.\n"),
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
