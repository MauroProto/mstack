---
name: motion
description: Video and motion graphics, on request. Use to put a UI inside a device frame, make a product photo or a product film of software and render it to MP4, or make animated dot art. Also holds a full video production method (show-reel) and guides for GSAP, Manim, p5.js, and ComfyUI. For the motion of an interface itself, use the design skill.
---

# motion

Explicit requests only. For animation inside an interface, read `better-motion` in the `design` skill.

`filming-software` is the piece that renders: it builds on `photographing-software`, which builds on `device-frames`.

## Video and images of software

| When | Read | Care |
|---|---|---|
| A screenshot, a recording, or a live UI inside a phone, laptop, or browser frame | `guides/device-frames/GUIDE.md` | Check the measurements of recent models against the maker's own source. Nobody verified them. |
| A photographic image of software on a device | `guides/photographing-software/GUIDE.md` | It downloads an environment photo from Poly Haven. Ask first. Nobody has run this guide. |
| A product film of software, rendered frame by frame to MP4 | `guides/filming-software/GUIDE.md` | Ask whose site it is before filming one that is not the user's. It never records in real time: measure the final file, not the preview. |
| A line-art, ink, or hand-drawn animation in SVG: figures that walk, a scene with wind and a day and night cycle | `guides/line-art-animation/GUIDE.md` | Needs Node 22.18 or later and Vite. Its capture script drives a local Chrome. Ask before installing. |
| Dot or ASCII art from a photo or a drawing, animated in a loop, on request | `guides/ascii-art/GUIDE.md` | Its Python scripts and JavaScript engine were read, not run. |

## Modules

| When | Read |
|---|---|
| Cutting, joining, overlays, or subtitles with ffmpeg | `modules/ffmpeg-cuts.md` |
| Planning the shots of a video and reviewing the sequence | `modules/shot-direction.md` |
| What happens at each cut, a demo cursor, captions over video | `modules/seams.md` |
| "How was this video made?", a shot-by-shot breakdown of a reference video, on request | `modules/reference-breakdown.md` |

## Guides for one technology

Each folder under `guides/` is a skill that someone else wrote for one technology, copied at the commit named in `guides/THIRD_PARTY.md`. Read a guide only when its signal matches the repo or the request. "On request" means: open it when the user asks for that tool, not because the repo matches.

- A guide is a copy with a date. Before you rely on a claim about a version, check the version the repo has installed.
- A guide shows the commands of its tool: installs, `@latest` runners, deploys, pushes. They are reference. Install, deploy, commit, push, or start a subagent only when the user asked.

| Signal | Read | Care |
|---|---|---|
| `gsap` in the dependencies | `guides/gsap-plugins/GUIDE.md`, `guides/gsap-react/GUIDE.md`, `guides/gsap-scrolltrigger/GUIDE.md` | Read the one that matches the task. Do not propose GSAP when the user named no library. |
| A video from a brief: an explainer, kinetic type, a product or launch film, a reel captured from a game, with narration, music, and localized versions | `guides/show-reel/GUIDE.md` | Its narration and image scripts call paid services: ask first. Its toolkit was read, not run. |
| A Manim project | `guides/manim-video/GUIDE.md` | Needs Manim CE, LaTeX, and ffmpeg. |
| p5.js sketches | `guides/p5js/GUIDE.md` | Defaults to p5.js 1.11.3 and says what changes in 2.x. |
| ComfyUI, local or cloud, on request | `guides/comfyui/GUIDE.md` | Ask first whether local or cloud. Its scripts install with `comfy-cli`: only on request. |

## Not copied

- The official Remotion skills, [remotion-dev/skills](https://github.com/remotion-dev/skills): the repository declares no license. Install them from their source.
