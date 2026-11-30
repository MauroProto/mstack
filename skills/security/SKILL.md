---
name: security
description: Security work. For now it holds two guides: gdp-ts (authorization as compile-time proofs in TypeScript) and REA for reverse engineering binaries. Use when the repo uses gdp-ts or the user asks to reverse engineer a binary with REA.
---

# security

The general security modules of this pack are not written yet.

## Guides for one technology

Each folder under `guides/` is a skill that someone else wrote for one technology, copied at the commit named in `guides/THIRD_PARTY.md`. Read a guide only when its signal matches the repo or the request. "On request" means: open it when the user asks for that tool, not because the repo matches.

- A guide is a copy with a date. Before you rely on a claim about a version, check the version the repo has installed.
- A guide shows the commands of its tool: installs, `@latest` runners, deploys, pushes. They are reference. Install, deploy, commit, push, or start a subagent only when the user asked.

| Signal | Read | Care |
|---|---|---|
| `gdp-ts` in the dependencies (authorization as compile-time proofs, TypeScript) | `guides/gdp-ts/GUIDE.md` | |
| Reverse engineering a binary with REA installed, on request | `guides/reverse-engineer-anything/GUIDE.md` | Do not register the server or install engines on your own. |
