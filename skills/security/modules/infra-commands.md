# Commands against infrastructure

For any command that changes a cloud account, a cluster, a database, DNS, or a deployment, through any CLI.

1. **Read the help of the exact subcommand** in the installed version before you propose flags. Flags change between versions, and a remembered flag can mean something else.
2. **Name the target in the command:** the project, account, region, cluster, namespace, or database. Do not rely on the active configuration or the current context. Print the current context first and show it.
3. **Simulate first when the tool can:** `--dry-run`, `--validate-only`, `plan`, `diff`, `--what-if`. Show the output before the real run.
4. **Ask before anything destructive or hard to undo:** delete, destroy, force, purge, overwrite, a change to IAM, a change to a firewall or to public access, a rotation, a restore. Say what it removes and whether it can be recovered.
5. **Read before writing.** Describe or list the resource, and confirm it is the one meant.
6. **Keep credentials out of the command line and the output.** Use the tool's own login or a secret store.

After the change, read the resource back and report what you observed.

---
Adapted from the procedure of `gcloud` (google/skills, Apache-2.0), rewritten for any CLI. The product reference is not included. See `../THIRD_PARTY.md`.
