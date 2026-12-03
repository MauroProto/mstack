# A new repository

For a project that is starting in an empty folder, or in a repo that has no README, no ignore file, and no build yet, and that should outlive the session. For a throwaway script, say that you are skipping this and go on.

Do these in order. Each one ends with a check you run, and a step whose check did not run is reported as not checked.

1. **Ignore file.** Build `.gitignore` from the toolchain you can see: the language, the package manager, the editor files. Always ignore `.env` and `.env.*`, then add `!.env.example` back. Every line should match a file this project produces. Check: after a build, `git status --short` shows no generated files.
2. **License.** The owner chooses it. With a choice, write `LICENSE` and use the same SPDX identifier in every manifest and in the README. With no choice, add no license and say that it is undecided.
3. **README.** What it is in one paragraph, the quickstart, and the exact build and test commands. Run every command before you write it down.
4. **Agent instructions.** The build, test, and lint commands, and what agents must not touch. Section 5 of the `context-audit` module of `mstack` says how to write the file.
5. **CI.** One small workflow that runs the same commands, character for character, as the README. Add a matrix only for a second real target. Check: the first run is green.

The commands live in one place and the others repeat that exact string. When the README, the agent file, and CI disagree, one of them is wrong.

`git init` and the first commit are the user's call, like any commit.

---
Adapted from `references/project-bootstrap.md` of `omh-idea-to-deploy` (rlaope/oh-my-hermes, MIT). The order, the checks, and the single source of commands are reworded and shortened. The automatic first commit and the `docs/` step are not included. See `../THIRD_PARTY.md`.
