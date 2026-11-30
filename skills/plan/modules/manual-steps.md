# Script for manual steps

For a setup or a migration with steps only a person can do: create an account, copy a key from a dashboard, click through a console. Write an interactive bash script that walks them through it, so that nobody has to explain it again.

`../scripts/wizard.template.sh` has the helpers: numbered stages, confirmation gates, opening a URL on macOS, Linux, and WSL, hidden entry for secrets, repeatable writes to `.env`, and `gh secret set` and `gh variable set`. Your job is the content.

## Steps

1. **Scope.** Read the repo before you ask: `.env.example`, the README, `docker-compose*`, framework config, and every `secrets.*` and `vars.*` reference in the CI workflows. List the stages in order. For each captured value, know where the person gets it, where it is written (`.env`, a GitHub secret, both, or nowhere), and whether it is secret. Show the list and let the user change it.
2. **Map each stage**: the URL, what to do there, where the value appears, which variable it fills. Where you do not know the current UI or the exact command, say so in the script. Do not invent a menu path.
3. **Write the script** from the template, one `stage` per step, in dependency order. Open the URL before you ask for its value. Use `ask_secret` for anything secret. Put a `confirm` before every irreversible action, and before any `gh secret set` show which repository it will write to.
4. **Check it without running it**: `bash -n`, and `shellcheck` if present. It opens browsers and waits for input, so trace it by reading: every value from step 1 is captured and lands where step 1 said, and each secret name matches the CI reference exactly.

Save it to a scratch path, tell the user how to run it, and delete it afterwards unless they want it kept. Commit it only when asked.

## When you must use a credential yourself

1. The person types it in their own terminal with `read -rsp`, into a file outside the repo created under `umask 077`. Check that the mode is 0600.
2. Pass it by file, as in `curl -H @file`. It never appears on a command line or in output, and you never read it.
3. Delete the file when the task ends.

---
Adapted from `wizard` (mattpocock/skills, MIT); `scripts/wizard.template.sh` is its `template.sh`, unchanged. The line that commits a repeatable script is replaced, and the repository check before `gh secret set` is added. The credential steps are adapted, with permission, from the Bitbucket and Azure DevOps references of Factory's Droid CLI. See `../THIRD_PARTY.md`.
