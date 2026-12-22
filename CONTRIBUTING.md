# Contributing

## Proposing a skill

Open an issue with the "Propose a skill" form. A candidate is taken when it does at least one of these:

- it carries facts that a model does not have or has out of date: the API of one version, values, pitfalls with a symptom and a fix;
- it stops a failure that agents make often;
- it ships a script that does a job the agent would do worse by hand;
- it gives criteria with values, not general advice.

It is left out when:

- its license does not allow a copy in a project under MIT and Apache-2.0;
- it sends telemetry by default;
- it installs, commits, uploads, or starts paid work without the user asking;
- it works only with sub-agents, or depends on a skill or a service that is not in the copy;
- it repeats what a model already does well.

## Testing a proposal

Compare the same task with and without the guide. Check whether the agent actually opened it and what changed in the result. Include a routine case where the guide should stay closed.

## Changing a module

Modules are in `skills/<skill>/modules/`. Keep the last line short, because it is read with the module every time: "Adapted from other projects", "Adapted from Apache-2.0 sources and modified", or "Written for mstack". When a module takes text from a new source, add a row to `THIRD_PARTY.md` that names it and says what changed, and the license text to `licenses/`.

## Changing a copied guide

Do not edit a file under `guides/` by hand: the next build overwrites it. Add the edit to the entry of that guide in `tools/vendor_tech.py`, say what changed in its last field, and rebuild:

```
python3 -I tools/vendor_tech.py --src <folder that holds the source clones>
```

Use `--only name,other-name` for a partial rebuild. The generator prepares all affected packs before replacing any of them. A missing source or failed edit leaves the published guides in place. If an ordinary replacement fails, the generator restores the original packs from its backup.

## Before a pull request

```
python3 -B -m unittest discover -s tests
```

Keep a pull request to one subject. Write in plain English: short sentences, one idea in each.
