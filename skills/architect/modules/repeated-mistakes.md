# Mistakes that agents repeat

On request, when the same class of mistake has happened at least twice in a repo. Change the repo so the next agent cannot make it.

Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. A change that looks right from one file should be right for the whole repo.

## Find the classes

Read recent commits, reverts, review comments, the agent instruction files, and the comments that explain workarounds. Group the mistakes into classes. A class counts once it has two incidents. Write down both.

For each class ask: would someone working with the repo as it is today make this mistake again? If something already prevents it, the class is closed.

## Fix at the highest level that works

1. **Remove it with architecture.** One owner per piece of state, one supported way per task. Hide internals so that the wrong import fails. Replace lists synced by hand with one source of truth. Delete the old way and the dead code an agent would copy.
2. **Make it fail to compile or to pass CI.** A type that cannot hold the bad state. Failing that, a lint or CI check whose message names the file, type, or function to use instead. When the pattern is already everywhere, fail only when a change adds more.
3. **Test the behavior.** Fix or delete a test that still passes when the behavior breaks.
4. **Write a rule in the docs last**, and only for a judgment call. Nothing fails when an agent skips a rule.

Choose the lightest defense that would have failed on a real past incident, and prove it: run the new check against that incident's code and watch it fail. The same command runs locally and in CI. An exception sits on the offending line with a reason and an expiry date.

Report each class with its evidence, the level you chose, and why a higher level did not work. Commit when asked.

---
Adapted from `correct` (pstack, MIT). The question about the repo as it is today is from `ce-compound` (EveryInc/compound-engineering-plugin, MIT). See `../THIRD_PARTY.md`.
