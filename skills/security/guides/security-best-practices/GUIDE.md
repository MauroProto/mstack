---
name: security-best-practices
description: Secure defaults and review checks by framework, for Go, Express, Next.js, React, Vue, jQuery, Django, FastAPI and Flask. Use when writing or reviewing a web backend or frontend in one of them.
---

# Secure defaults by framework

Open every file that matches the project, the backend and the frontend both. Each one lists rules with an ID, the insecure pattern, how to detect it, and the fix.

| Stack | Read |
|---|---|
| Go backend | `references/golang-general-backend-security.md` |
| Express | `references/javascript-express-web-server-security.md` |
| Next.js | `references/javascript-typescript-nextjs-web-server-security.md` |
| React | `references/javascript-typescript-react-web-frontend-security.md` |
| Vue | `references/javascript-typescript-vue-web-frontend-security.md` |
| jQuery | `references/javascript-jquery-web-frontend-security.md` |
| A frontend with no framework above, or not chosen yet | `references/javascript-general-web-frontend-security.md` |
| Django | `references/python-django-web-server-security.md` |
| FastAPI | `references/python-fastapi-web-server-security.md` |
| Flask | `references/python-flask-web-server-security.md` |

## What reviews get wrong

- **Missing TLS in development is not a finding.** TLS often ends at a proxy that is not in the repo.
- **A `Secure` cookie breaks a site served over plain HTTP.** Set it when the deployment uses TLS, behind a setting that local development can turn off.
- **Do not recommend HSTS in passing.** Browsers remember it: a mistake locks users out for as long as `max-age` lasts.
- **A rule the project overrides on purpose is not a finding.** Read its docs first, and say which rule is overridden.
- **A fix can break callers that relied on the insecure behavior.** Look for them before you change it, and fix one finding at a time.

---
Modified by mstack from openai/skills (Apache-2.0). The `agents/` metadata file is not copied. `GUIDE.md` is rewritten as an index of the ten references, with the notes on TLS, cookies and HSTS. The original describes a general review workflow. See `../THIRD_PARTY.md`.
