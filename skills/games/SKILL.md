---
name: games
description: Game AI research. Open it without being asked when the work turns a game into a reinforcement-learning environment, builds a fast simulator or a replay viewer for one, or trains an agent to play it, or turns sprite sheets into animation frames, or before saying a browser game works. Use to decompile or wrap a game into a simulator, verify it visually against the real game, benchmark training speed, bootstrap a policy from scripted teachers, and run a research loop under a budget or toward a target score.
---

# games

Use the matching guide or module. Run simulator and replay checks in the current session. Delegate only when the user explicitly asks. A budget sets a limit. Get authorization before paid runs, installations, uploads or changes to Git history. Preserve unrelated work.

| Signal in the request or the repo | Read |
|---|---|
| Turning a game into an RL environment; a fast simulator; a replay viewer built from the game's own assets; training an agent to play; an autonomous research campaign on a game | `guides/game-autoresearch/GUIDE.md` |
| Character sprite sheets from an image model, cut into aligned frames of equal size | `guides/sprite-forge/GUIDE.md` |
| Before saying a browser game or an interactive scene works | `modules/playable.md` |

The files of `game-autoresearch`, by phase:

| Phase | File |
|---|---|
| Wrap an existing game, or decompile one into a Rust simulator | `guides/game-autoresearch/references/decompile-and-rust-sim.md` |
| The visual replay verifier | `guides/game-autoresearch/references/visual-replay-verifier.md` |
| Hardware, the fast training stack, and throughput profiling | `guides/game-autoresearch/references/fast-rl-stack-and-hardware.md` |
| Teachers, behavioral cloning, PPO, rewards, and action masks | `guides/game-autoresearch/references/rl-training-rewards-and-teachers.md` |
| Loop modes, clean evaluation, and the mistakes agents make | `guides/game-autoresearch/references/research-loop-adapters-and-pitfalls.md` |

Three scripts come with it. Their paths are relative to the guide's folder, so call them by their full path from the project:

- `scripts/init_autoresearch_project.py` creates the workspace.
- `scripts/budget_ledger.py` checks the budget. Reserve and settle each job with one stable ID. Reuse it on retry and investigate any conflicting amounts.
- `scripts/profile_bottleneck.py` reads a short benchmark and names the bottleneck and the cost per million steps.

When the question is about the statistics of a result, a data split, or a training run that misbehaves, the `ml` skill has the guides for that.

The guides are copies with a date, at the commit named in `guides/THIRD_PARTY.md`. Check prices and library versions against what is current.
