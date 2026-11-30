---
name: motion
description: Animation and video. For now it holds guides for one technology each: GSAP, Manim, p5.js, and ComfyUI. Use when the repo or the request names one of them.
---

# motion

The general motion modules of this pack are not written yet.

## Guides for one technology

Each folder under `guides/` is a skill that someone else wrote for one technology, copied at the commit named in `guides/THIRD_PARTY.md`. Read a guide only when its signal matches the repo or the request. "On request" means: open it when the user asks for that tool, not because the repo matches.

- A guide is a copy with a date. Before you rely on a claim about a version, check the version the repo has installed.
- A guide shows the commands of its tool: installs, `@latest` runners, deploys, pushes. They are reference. Install, deploy, commit, push, or start a subagent only when the user asked.

| Signal | Read | Care |
|---|---|---|
| `gsap` in the dependencies | `guides/gsap-plugins/GUIDE.md`, `guides/gsap-react/GUIDE.md`, `guides/gsap-scrolltrigger/GUIDE.md` | Read the one that matches the task. Do not propose GSAP when the user named no library. |
| A Manim project | `guides/manim-video/GUIDE.md` | Needs Manim CE, LaTeX, and ffmpeg. |
| p5.js sketches | `guides/p5js/GUIDE.md` | Defaults to p5.js 1.11.3 and says what changes in 2.x. |
| ComfyUI, local or cloud, on request | `guides/comfyui/GUIDE.md` | Ask first whether local or cloud. Its scripts install with `comfy-cli`: only on request. |

## Not copied

- The official Remotion skills, [remotion-dev/skills](https://github.com/remotion-dev/skills): the repository declares no license. Install them from their source.
