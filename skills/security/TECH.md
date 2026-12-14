# security references

Paths are relative to this pack. Open the matching file only. Check versions against the project.

Use these as defensive references. Check actual framework versions. Keep code local. A local Semgrep run needs both local rules and telemetry off.

- Data exposure → `guides/wrdn-data-exfil/GUIDE.md`. See the DNS caveats on the marked Python and TypeScript examples.
- Code execution risks → `guides/wrdn-code-execution/GUIDE.md`. Personal data → `guides/wrdn-pii/GUIDE.md`. Resource exhaustion → `guides/wrdn-dos-review/GUIDE.md`.
- GitHub Actions → `guides/wrdn-gha-workflows/GUIDE.md`. Check scope before querying remote settings.
- Coverage reference → `guides/attack-classes/GUIDE.md`.
- Postgres or Supabase → `guides/supabase-postgres-best-practices/GUIDE.md`. TypeScript authorization → `guides/gdp-ts/GUIDE.md`.
- REA only on explicit request → `guides/reverse-engineer-anything/GUIDE.md`. Never install engines or register servers implicitly.
