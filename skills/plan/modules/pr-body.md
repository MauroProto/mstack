# Pull request body

For writing or updating the description of a pull request. It is a cover note for the reviewer. It is not a changelog, a template, or a list of files.

Read the whole branch diff against the base before you write, not only the last commit or the old description. When the repo has a pull request template (`.github/pull_request_template.md` or `.github/PULL_REQUEST_TEMPLATE/`), keep its headings in their order.

## What it says

1. **The world before the change**, in the present tense, without mentioning the diff. A reader who stops here knows which problem exists.
2. **The mechanism, as an argument**: we do X because Y, and that works because Z. One concrete artifact per idea: the line that changed meaning, a small table, a request and its response, a number.
3. **The assumption the change relies on**, and what would show it to be false.
4. **What is deliberately not here**, and where it goes.
5. **Evidence**: before and after. A screenshot for a visual change; otherwise the test that failed and now passes, or the output. A number comes with where it was measured and how many runs. Name only the checks you saw run, each with what it showed. A check that was planned, left to CI, or run on another branch goes on its own line as not run, with the reason. Tick a template's checkbox only for a check that ran.
6. **Merge risk**: can it be rolled back cheaply, and what could it affect.

Define the one term the change hinges on, the first time it appears.

## How much

| Change | Body |
|---|---|
| Small or obvious | One paragraph, no headings |
| Feature, fix, refactor | What changed and its effect; root cause or approach when not obvious |
| Contract or breaking change | The affected API, schema, config, or CLI surface, with compatibility and migration |
| Broad or generated | The organizing idea, why the breadth is needed, where to start reviewing |

Length follows novelty. Use headings only when there is enough text to navigate. Add a diagram, a tree, or a small diff sketch only when it saves the reviewer from rebuilding it in their head, and introduce it with one sentence that says what to notice.

## Do not

- Do not add empty sections, or default "Summary", "Changes", and "Test plan" headings.
- Do not narrate the review history. When you refresh a body, describe the PR as it is now.
- Do not lose attachments. Before you replace a body, read the current one and carry over its images, videos, and links: an uploaded image exists only as the URL in that text.
- Do not paste routine validation. Mention a check only when it changes the risk.

---
Adapted from `pr` (mattpocock/skills, MIT), `pr-writer` (getsentry/skills, Apache-2.0; the body shapes and the boundaries are reworded here), and `kev-pr-description` (jaredpalmer/kev, Apache-2.0; the six points are reworded here). The commands that create a branch, commit, and open the PR are not included. The template and the split between checks that ran and checks that did not are adapted from `omh-commit-pr-authoring` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
