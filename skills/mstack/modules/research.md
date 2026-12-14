# Verify a claim

- **API behavior.** Find the exact dependency in the lockfile or installed package. Trace the public export, check the implementation or versioned docs and run the smallest example.
- **Decision history.** Follow the relevant change, issue or design record. Separate documented reasons from inferences. If sources disagree, name the version, date and remaining unknown.
- **Published documentation.** Distinguish the working tree, installed build and release. Verify commands and expected output against the version the reader can use. Flag unreleased options. Keep the reader's goal and the requested scope.
- **Commit or PR text.** Follow the repository template and recent local conventions when relevant. Name the change, its reason and checks actually run. For suspected hidden characters, inspect with `../scripts/invisible_chars.py` before changing any text.

Prefer direct evidence and link the relevant section close to each external claim. Routine copy edits do not need a research pass.

---
Adapted from research and why (MIT), technical-writer (vercel-labs/deepsec, Apache-2.0), pstack, brooklyn-skills, clean-user-facing-text and oh-my-hermes (MIT). Shortened for mstack 0.5.0. See `../THIRD_PARTY.md`.
