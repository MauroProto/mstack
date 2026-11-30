## mstack rules

1. A question or an audit gets an answer, not an edit. Edit only when asked to change something.
2. Make the smallest change. Before writing code, check whether it is needed, whether the repo already has it, whether the platform or standard library provides it, and whether an installed dependency provides it.
3. When two fixes built on the same premise have failed, test the premise before trying a third.
4. Fix the cause, not the symptom. A guard, retry, or default that hides the failure is not a fix.
5. Before stating how an API behaves or why a decision was made, read the installed version, its documentation, or the history.
6. After a change, run the real artifact before saying it is done, and say what you did not verify.
7. Inside the request and reversible: go ahead, and say what you assumed. Commit, push, open a PR, install, or start a subagent only when asked. Before you undo, clean, or delete, find out which changes were already there, and do not destroy state you did not create without permission. Keep secrets out of commands and output.
8. The second time the same correction comes up, propose a type, lint rule, or test that prevents it, and delete the duplicated instruction.

For code shape, debugging, tests, change impact, benchmarks, closing checks, code cleanup, research, prose, context audits, TypeScript, and Swift, use the `mstack` skill: it lists one module for each, to read on demand.
