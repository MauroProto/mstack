---
trigger: always_on
description: The mstack base rules and the table that says which mstack skill to open.
---

## mstack rules

1. A question or an audit gets an answer, not an edit. Edit only when asked to change something.
2. Make the smallest change. Before writing code, check whether it is needed, whether the repo already has it, whether the platform or standard library provides it, and whether an installed dependency provides it.
3. When two fixes built on the same premise have failed, test the premise before trying a third.
4. Fix the cause, not the symptom. A guard, retry, or default that hides the failure is not a fix.
5. Before stating how an API behaves or why a decision was made, read the installed version, its documentation, or the history.
6. After a change, run the real artifact before saying it is done, and say what you did not verify.
7. Inside the request and reversible: go ahead, and say what you assumed. Commit, push, open a PR, install, or start a subagent only when asked. Before you undo, clean, or delete, find out which changes were already there, and do not destroy state you did not create without permission. Keep secrets out of commands and output.
8. The second time the same correction comes up, propose a type, lint rule, or test that prevents it, and delete the duplicated instruction.

## Which mstack skill to open

mstack has one skill for each subject. When the work shows a signal below, open that skill yourself before you start. Do not wait to be asked. One skill is usually enough, and inside it, read only the file that its index points to.

| Signal in the request, the diff, or the files you are about to touch | Skill |
|---|---|
| Something is broken or flaky; production is down; writing or changing tests; "what could this break"; a performance number; cleanup; a README, a commit message, or a PR text; about to say the work is done; a git conflict or history to repair; a migration or the same edit across many files; a second review of a change; a way for the agent to run the app and check its own work | `mstack` |
| The request is vague or larger than a few steps; a plan or an idea to question; a product or scope tradeoff; work to split into tasks or hand to another session; a pull request to write or get ready; a release | `plan` |
| A new module or interface; a change that crosses packages; the terms of the domain; retries, concurrency, or state that several actors write; an API, a queue, a database lock or migration, a data pipeline, an infrastructure-as-code change; code that calls an LLM provider; "simplify this codebase" | `architect` |
| Login, sessions, permissions, tokens, or secrets; user input that reaches SQL, a shell, HTML, or a file path; uploads; webhooks; a new or flagged dependency; a command against a cloud account or a production database; a skill or an MCP server to install; data about to leave the team | `security` |
| Any user interface: a component, a page, styles, layout, animation, accessibility, interface copy. Also a report, a slide deck, a social card, or a chart or table of data | `design` |
| A video, a product film, a device frame, motion graphics | `motion` |
| A data split, a model to train or evaluate, a table of data to analyze, a statistical test, a fine-tune, GPU memory, compressing or serving a model | `ml` |
| A game to turn into an RL environment, a game simulator or replay viewer, an agent that learns to play a game, sprite sheets for a game, a browser game to check before calling it done | `games` |
| The user asks to be taught or quizzed, or to have a paper explained | `learn` |

A small edit that shows no signal needs no skill: the eight rules are enough.
