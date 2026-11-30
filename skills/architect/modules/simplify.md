# Simplify a codebase

The aim is fewer concepts and obligations that the codebase has to keep coherent. Fewer lines is supporting evidence, not the goal. A run may conclude that what you inspected is justified.

## Mode and scope

- **Survey**, for an audit or "what could we remove?". Read-only. Return ranked candidates with evidence.
- **Change**, when the user asked to simplify, remove, or consolidate. Prove each cut, make it, and check what survives.

Focused scope covers the subsystem the user named, thoroughly, before looking outward. Broad scope partitions the system and accounts for every part.

## Where to start

Start with the files that change most: `git log --since="6 months ago" --name-only --pretty=format: | sort | uniq -c | sort -rn | head -30`. Complexity in a file nobody touches costs little. Complexity in a file edited every week is paid every week.

## Map the contract first

1. Read the repo's instructions, decision records, manifests, and test guidance. Mark what is vendored, generated, a migration, or a public package.
2. Trace the run-time path from the entry points through configuration, registration, dispatch, persistence, and the wire. Note what is public, loaded dynamically, persisted, or kept for compatibility.
3. In Change mode, find the real verification commands and run them before you start. A baseline that already fails limits what the final checks can prove.

Search results, compiler output, and dead-code tools give leads. A lead is not a finding until you have looked at who consumes the thing at run time.

Do not weaken authorization, validation at a trust boundary, isolation, accessibility, protection against data loss, compatibility of stored formats, or cleanup. A change to one of those is its own task, with its own permission.

## One record per candidate

```text
Candidate:    the exact contract, representation, or layer to remove or merge
Burden:       the concepts, syncing, or testing it costs
Reachability: consumers in production, outside it, dynamic, external, persisted
Rationale:    why it exists, and whether that reason still holds
Cut:          declarations, branches, artifacts, docs, and dependencies affected
Consequence:  the capability or compatibility given up
Risk:         strength of the evidence, reach, reversibility
Proof:        the smallest check that would expose a wrong cut
Net effect:   concepts removed, minus the machinery the change adds
```

A candidate whose net effect is zero or negative is dropped. Report what you did not inspect as a blind spot.

---
Adapted from `simplify-codebase` (tt-a1i/archify, MIT, the skill's own license). The two modes, the contract map, and the proof record are shortened; its reference files are not included. Starting from the files that change most is new. See `../THIRD_PARTY.md`.
