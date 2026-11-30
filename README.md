# mstack

A plugin of skills for coding agents. Work in progress.

| Skill | What it covers |
|---|---|
| `mstack` | The base: eight rules for coding work and modules for debugging, tests, code shape, change impact, measuring, closing and review, cleanup, research, and prose |
| `plan` | Interviewing a plan, sharpening a request, prototypes, splitting work into tasks, handoffs, and pull requests |
| `architect` | Module design, package boundaries, the domain model, simplification, retries and shared state |
| `security` | A review in four steps (security model, discovery, verification, fix), dependency alerts, auditing a skill or MCP server, incidents, and reference guides by class of bug |
| `design`, `motion` | For now, guides for one technology each. Their general modules are not written yet |
| `mesa` | Asks several AI models the same question and compares their votes (in Spanish for now) |

Each pack also holds guides for one technology, under `guides/`. They are skills written by other people, copied at a named commit. `guides/THIRD_PARTY.md` in each pack lists the source, the commit, the license, and what changed. The license texts are in `guides/licenses/` and `licenses/`.

## Try it

```
claude --plugin-dir /path/to/mstack
```

## Tests

```
python3 -B -m unittest discover -s tests
```

`docs/catalogo.md` and `web/` are the working notes of the selection, in Spanish.
