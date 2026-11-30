# A verification skill for one project

A project-local skill that tells any agent how to start this app, use it the way a user does, and capture proof. Write it once and every later session can check its own work without asking a person to click.

On request ("make a verification skill for this repo", "teach the agent to run the app"). When nobody asked and you notice that the same manual check keeps falling to the user, propose it in one line and go on.

The reader of the skill is an agent that has never seen the app and opens the file in the middle of a task. Write for that reader.

## 1. Learn the app from the repo

Answer these from the code and the docs. Ask the user only what you cannot observe.

- **Surface.** What a user touches: a web page, a CLI, a desktop app, an API, a mobile app, a library. Pick the main one and note the rest.
- **Run.** How the app starts locally. Prefer the repo's own dev command. Note ports, environment variables, seed data, and sign-in.
- **Drive.** How an agent can operate it. Use what the repo already has first: browser tests, expect scripts, endpoints you can curl, a debug port. Only then a generic recipe: a browser driver for web and Electron, a terminal session for a CLI, plain HTTP for a service.
- **Observe.** What can be captured: screenshots, terminal output, response bodies, logs, exit codes, database state.
- **Isolate.** Whether two instances can run side by side with their own ports and data. If they cannot, the skill says so and refuses to drive an instance someone else is using.

If the checkout does not build or start, fix that first or report exactly where it fails. A skill written against a broken base teaches wrong steps.

## 2. Write the skill

Put it where the project's agent reads skills, as `verify-<app>/SKILL.md`, with a name and a description that say which app, which surface, and when to use it. Every section comes from what step 1 found. Leave no placeholder.

- **Launch.** The exact command, and how to tell the app is ready: a log line, a prompt, a page that answers. Ready means usable from an empty data directory, with migrations and seed data applied. A health check can pass while setup is still running.
- **Doctor.** One read-only check: is the process up, is it this build, is the port ours, is the sign-in valid. An agent runs it first when anything looks off.
- **Drive.** The steps with the real selectors and commands of this repo. Prefer stable handles (labels, data attributes, prompt strings, route paths) over coordinates.
- **Evidence.** What to capture and where it goes. Use the path a user takes, not an internal setter or a test-only endpoint. Capture the action and the state that results, and check side effects (rows written, files created, messages sent) besides what is visible. When the safe path is a dry run, observe what it really skips.
- **Cleanup.** How to stop what this run started. Stop processes by the id you started, never by name. Cleanup removes instances and scratch state and leaves the evidence.

Any script the skill ships is shown with its exact call.

## 3. Map the main features

Add one short file for each of the three to five features a user reaches most. Each says what the feature is, how a user gets to it, how to drive it, and which observable end state proves it works. When seed data lacks what a feature needs, write that down as a known gap; do not invent a pass.

## 4. Prove it before you hand it over

Follow your own skill once from the start: launch, doctor, drive one mapped feature, capture, clean up. Then confirm the evidence is still there. Fix what fails, and run the cleanup after every failed attempt. A skill that was never run is a draft.

When you proved it on a stand-in (a container for a fresh machine, a local stack for a remote one), list each setup step the stand-in did that the real target will not.

Leave the new files uncommitted and say where they are. When the app changes, the skill changes with it: a step that no longer works gets fixed in the skill, not worked around in the session.

---
Adapted from `create-verification-skill` (pstack, MIT). The folder is no longer tied to one tool, the delegated runs and the maintenance command are removed, and the proposal in one line is new. See `../THIRD_PARTY.md`.
