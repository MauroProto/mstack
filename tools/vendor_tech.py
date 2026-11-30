#!/usr/bin/env python3
"""Rebuild skills/<pack>/guides/ from local clones of the source repositories.

Usage: python3 -I tools/vendor_tech.py --src <dir with the clones>

Each entry names a clone, the folder of one skill inside it, and the edits
mstack makes to the copy. The script deletes the copy and builds it again, so
it is safe to rerun. An edit whose text is not found stops the run: the source
changed and the edit has to be reviewed.

The script only copies and edits text. It runs nothing from the sources.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

# pack -> the copied skills it holds, under skills/<pack>/guides/
PACKS = {
    "mstack": ["playwright-cli", "agent-desktop", "agent-desktop-macos", "obsidian-markdown", "obsidian-bases", "json-canvas", "obsidian-cli", "obsidian-headless", "knap", "defuddle", "pdfx"],
    "architect": ["supabase", "postgresql-table-design", "ai-sdk", "workers-best-practices", "wrangler", "durable-objects", "vercel-optimize", "evals-start", "error-discovery", "eval-audit", "write-code-eval", "write-judge-prompt", "validate-evaluator", "generate-synthetic-data", "build-review-interface", "evaluate-rag"],
    "design": ["shadcn", "vercel-react-best-practices", "vercel-composition-patterns", "vercel-react-view-transitions", "vercel-react-native-skills", "narrow-react-prop-types", "animate-expo", "ask-sonner", "astryx", "libraries-dev", "pretext", "modern-web-guidance", "fixing-metadata", "web-performance-audit", "chrome-extensions", "anatomy"],
    "motion": ["gsap-plugins", "gsap-react", "gsap-scrolltrigger", "manim-video", "p5js", "comfyui"],
    "security": ["gdp-ts", "reverse-engineer-anything"],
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
    "tech-src/humanlayer_skills": ("humanlayer/skills", "MIT", "LICENSE"),
}


def sub(path, old, new, count=1):
    """Exact replacement. count=None replaces every occurrence (at least one)."""
    return ("sub", path, old, new, count)


def rm(path):
    """Leave one file out of the copy."""
    return ("rm", path)


def rx(path, pattern, new):
    """Regex replacement that must match exactly once."""
    return ("rx", path, pattern, new)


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
        ],
        "The command that ran on load and the pre-approved tool list are removed.",
    ),
    "workers-best-practices": ("tech-src/cloudflare", "skills/workers-best-practices", [], ""),
    "wrangler": ("tech-src/cloudflare", "skills/wrangler", [], ""),
    "durable-objects": ("tech-src/cloudflare", "skills/durable-objects", [], ""),
    "vercel-react-best-practices": ("review/vercel-labs_agent-skills", "skills/react-best-practices", [], ""),
    "vercel-composition-patterns": (
        "review/vercel-labs_agent-skills",
        "skills/composition-patterns",
        [
            sub("GUIDE.md", "Don't use `forwardRef`; use `use()` instead of `useContext()`", "Don't use `forwardRef`; `use()` can read context", None),
            sub("AGENTS.md", "Don't use `forwardRef`; use `use()` instead of `useContext()`", "Don't use `forwardRef`; `use()` can read context", None),
            sub("rules/_sections.md", "Don't use `forwardRef`; use `use()` instead of `useContext()`", "Don't use `forwardRef`; `use()` can read context"),
            sub("AGENTS.md", "and `use()` replaces `useContext()`.", "and `use()` can read context."),
            sub("rules/react19-no-forwardref.md", "and `use()` replaces `useContext()`.", "and `use()` can read context."),
            rx(
                "AGENTS.md",
                r"\*\*Incorrect: useContext in React 19\*\*\n\n```tsx\n[^\n]*\n```\n\n\*\*Correct: use instead of useContext\*\*\n\n```tsx\n[^\n]*\n```\n\n`use\(\)` can also be called conditionally, unlike `useContext\(\)`\.",
                "`use(MyContext)` reads context and, unlike `useContext()`, can be called conditionally. `useContext()` still works in React 19 and is not an error.",
            ),
            rx(
                "rules/react19-no-forwardref.md",
                r"\*\*Incorrect \(useContext in React 19\):\*\*\n\n```tsx\n[^\n]*\n```\n\n\*\*Correct \(use instead of useContext\):\*\*\n\n```tsx\n[^\n]*\n```\n\n`use\(\)` can also be called conditionally, unlike `useContext\(\)`\.",
                "`use(MyContext)` reads context and, unlike `useContext()`, can be called conditionally. `useContext()` still works in React 19 and is not an error.",
            ),
        ],
        "The rule that called `useContext()` incorrect in React 19 is reworded: `useContext()` still works.",
    ),
    "vercel-react-view-transitions": (
        "review/vercel-labs_agent-skills",
        "skills/react-view-transitions",
        [
            sub(
                "GUIDE.md",
                "Implement every pattern that fits the app. Only skip a pattern if the app has no use case for it.",
                "Implement the patterns the user asked for, and propose the others that fit the app.",
            )
        ],
        "The order to implement every pattern that fits is replaced.",
    ),
    "vercel-react-native-skills": ("review/vercel-labs_agent-skills", "skills/react-native-skills", [], ""),
    "vercel-optimize": ("review/vercel-labs_agent-skills", "skills/vercel-optimize", [], ""),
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
    "libraries-dev": ("review6/Jakubantalik_Libraries.dev", "skills/libraries-dev", [], ""),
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
    "modern-web-guidance": ("review2/GoogleChrome_modern-web-guidance", "skills/modern-web-guidance", "MWG", "`GUIDE.md` is rewritten to search the copied guides in `guides/`. The order to run it first on every web task, the `npx -y modern-web-guidance@latest` commands, the `legacy-scan` flow, and the required disclosure section are removed. The guides are unchanged."),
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
    "pretext": ("x/repos/NousResearch_hermes-agent", "optional-skills/creative/pretext", [], ""),
    "p5js": (
        "x/repos/NousResearch_hermes-agent",
        "skills/creative/p5js",
        [sub("GUIDE.md", 'use `skill_view(name="p5js", file_path="references/...")` to load specific reference files as needed during implementation', "read the specific file under `references/` when the implementation needs it")],
        "The call to `skill_view`, a tool only Hermes has, is replaced.",
    ),
    "anatomy": ("x/repos/NousResearch_hermes-agent", "optional-skills/creative/anatomy", [], ""),
    "pdfx": ("x/repos/solisoft_pdfx-skills", "skills/pdfx", [], ""),
    "reverse-engineer-anything": ("review/morluto_rea", ".agents/skills/reverse-engineer-anything", [], ""),
    "animate-expo": ("review3/emilkowalski_skill", "skills/animate-expo", [rx("GUIDE.md", GREETING, "")], "The fixed opening reply is removed."),
    "gdp-ts": ("tech-src/rauchg_gdp-ts", "skills/gdp-ts", [], ""),
    "narrow-react-prop-types": (
        "tech-src/humanlayer_skills",
        "plugins/narrow-react-prop-types/skills/narrow-react-prop-types",
        [
            rm("references/agent-narrow-component-props.yml"),
            rm("references/narrow-component-props-memory.md"),
            sub(
                "GUIDE.md",
                "For an example recurring GitHub Actions workflow that runs this skill through CodeLayer, see `references/agent-narrow-component-props.yml`. Its example agent memory file is `references/narrow-component-props-memory.md`. For CI agent response formatting",
                "For CI agent response formatting",
            ),
        ],
        "The example GitHub Actions workflow that runs an agent on a schedule, and its memory file, are not included.",
    ),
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

1. List `guides/`. It has one folder per area: `accessibility`, `built-in-ai`, `css`, `forms`, `html`, `js`, `performance`, `privacy`, `pwa`, `security`, `ui-atoms`, `ui-behaviors`, `ui-components`, `user-experience`, `visual-design`, `wasm`, `webmcp`.
2. Search the file names and the text for the capability or the UI primitive, not for the user's wording: for "confirm before delete", search `dialog` or `modal`.
3. Read the guide that matches, in full. Read the area's general guide too when there is one. If nothing matches, go on without one.

## Check the result

Before you finish, compare the code with the guide: the modern pattern and the fallback it names are applied, and nothing was added that the user did not ask for.

"""


def git(clone, *args):
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout.strip()


def copy_tree(src, dst):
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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True, type=pathlib.Path)
    src = parser.parse_args().src.resolve()

    if sorted(PACK_OF) != sorted(SKILLS):
        sys.exit("PACKS and SKILLS name different skills")
    for pack in PACKS:
        shutil.rmtree(SKILLS_DIR / pack / "guides", ignore_errors=True)

    info = {}
    for clone, (repo, spdx, license_file) in REPOS.items():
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
    for name, (clone, folder, edits, changed) in SKILLS.items():
        pack = PACK_OF[name]
        dst = SKILLS_DIR / pack / "guides" / name
        if clone not in used[pack]:
            used[pack].append(clone)
        copy_tree(src / clone / folder, dst)
        if edits == "MWG":
            rewrite_mwg(dst)
        else:
            for edit in edits:
                apply(dst, edit)
        repo, spdx, commit, date, license_name, _, _ = info[clone]
        files = sum(1 for p in dst.rglob("*") if p.is_file())
        note = "`SKILL.md` is renamed `GUIDE.md`." + (" " + changed if changed else "")
        if changed and spdx == "Apache-2.0":
            guide = dst / "GUIDE.md"
            guide.write_text(guide.read_text(encoding="utf-8").rstrip("\n") + f"\n\n---\nModified by mstack from {repo} (Apache-2.0). {changed} See `../THIRD_PARTY.md`.\n", encoding="utf-8")
        rows[pack].append(f"| `{name}/` | `{folder}`, [{repo}](https://github.com/{repo}) | `{commit}`, {date} | {spdx} | {files} | {note} |")

    total = 0
    for pack in PACKS:
        guides = SKILLS_DIR / pack / "guides"
        (guides / "licenses").mkdir()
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
        ]
        for clone in used[pack]:
            repo, spdx, _, _, license_name, holder, text = info[clone]
            (guides / "licenses" / license_name).write_text(text, encoding="utf-8")
            lines.append(f"- {repo}: {holder or 'see the license file'}. `licenses/{license_name}`")
        (guides / "THIRD_PARTY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        total += sum(1 for p in guides.rglob("*") if p.is_file())
        print(f"{pack}: {len(rows[pack])} skills")
    print(f"{len(SKILLS)} skills, {total} files")


if __name__ == "__main__":
    main()
