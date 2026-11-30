---
name: pdfx
description: Generate PDFs and EN 16931 Factur-X e-invoices from JSON, or parse a received Factur-X / UBL invoice, through the PDFx HTTP API (pdfx.fr). Use when the user mentions PDFx, pdfx.fr, Factur-X, ZUGFeRD, Peppol/UBL invoices, PDF/A-3 invoices, or wants invoice/quote/report PDFs generated from JSON without a headless browser.
license: MIT
compatibility: Requires network access to https://pdfx.fr and an API key in PDFX_API_KEY (free tier available)
metadata:
  author: solisoft
  version: "1.0"
  homepage: https://pdfx.fr
---

# PDFx — PDFs and Factur-X invoices by API

PDFx renders a PDF from a JSON *template* plus JSON *data*, in a few milliseconds,
with no headless browser. It also produces **Factur-X** invoices (PDF/A-3b with the
EN 16931 CII XML embedded, totals and VAT computed for you) and **reads** received
invoices (Factur-X, ZUGFeRD, UBL / Peppol BIS 3.0) back into one stable JSON shape.

Base URL: `https://pdfx.fr/api/v1`. Full contract: `https://pdfx.fr/openapi.json`.
Nothing you send is stored: the template and data are used for the render, then dropped.

## Authentication

Every render call needs an API key, created in the dashboard at https://pdfx.fr
(the key is shown once). Read it from the `PDFX_API_KEY` environment variable — never
hard-code it — and send it in either header:

```
Authorization: Bearer pdfx_…
X-Api-Key: pdfx_…
```

Limits and the current numbers (requests per minute, free monthly quota) are in
[references/api.md](references/api.md).

## Recommended workflow

1. **Start from the catalog, not from a blank template.** `GET /api/v1/templates` is
   public (no key) and lists ready-made documents: `invoice`, `invoice_compliant`
   (Factur-X), `quote`, `credit_note`, `receipt`, `statement`, `report`, `letter`…
   `GET /api/v1/templates/{name}` returns the template **and** its sample data (and,
   for Factur-X entries, the typed `invoice` and the XML).
2. **Replace the data**, keep the template — then post with `template_name`. Only
   write a custom template when the layout itself must change; the model is
   described in [references/template-model.md](references/template-model.md).
3. **Read `warnings`** in every response (JSON body, or the `X-Pdfx-Warning` header
   on binary responses). A glyph missing from the font is *removed*, not boxed, and
   the render still succeeds — the warning names the font family to declare.
4. **Recolor with `options.theme`** instead of editing the template
   (`{"accent": "#B3261E", "ink": "#1B1A17"}`; missing keys keep the default palette).

## The three calls

**A PDF from a catalog template** (`POST /api/v1/pdf`):

```bash
curl -X POST https://pdfx.fr/api/v1/pdf \
  -H "Authorization: Bearer $PDFX_API_KEY" -H "Content-Type: application/json" \
  -d '{ "template_name": "invoice", "data": { "invoice": { "number": "F-2026-0042" } } }' \
  -o invoice.pdf
```

Send `"template": { … }` instead of `template_name` for your own template. Add
`Accept: application/json` to get `{ "pdf": "<base64>", "bytes", "render_ms", "warnings" }`.

**A compliant Factur-X invoice** (`POST /api/v1/facturx`) — give the typed `invoice`,
PDFx computes totals, VAT and the CII XML:

```bash
curl -X POST https://pdfx.fr/api/v1/facturx \
  -H "Authorization: Bearer $PDFX_API_KEY" -H "Content-Type: application/json" \
  -d '{
    "template_name": "invoice_compliant",
    "invoice": {
      "number": "F-2026-0042", "issue_date": "2026-09-04", "currency": "EUR",
      "seller": { "name": "Meridian SAS", "vat_id": "FR12345678901", "legal_id": "512 345 679 00017",
                  "country": "FR", "address_line": "12 rue des Lilas", "postcode": "69003", "city": "Lyon" },
      "buyer":  { "name": "Client SARL", "country": "FR",
                  "address_line": "8 avenue de la Gare", "postcode": "75010", "city": "Paris" },
      "lines":  [ { "name": "Consulting", "quantity": 3, "unit_price": 450, "vat_rate": 20 } ]
    }
  }' -o invoice-facturx.pdf
```

**Read a received invoice** (`POST /api/v1/facturx/parse`) — `pdf` (base64) or `xml`
(CII or UBL, plain text); the XML is extracted from the PDF for you:

```bash
curl -X POST https://pdfx.fr/api/v1/facturx/parse \
  -H "Authorization: Bearer $PDFX_API_KEY" -H "Content-Type: application/json" \
  -d "{ \"pdf\": \"$(base64 -w0 received.pdf)\" }"
```

The answer is `{ "invoice": {…}, "syntax": "CII"|"UBL", "profile", "conformity": { "ok",
"missing", "warnings" }, "source" }`. Absent fields are `null`, never omitted; dates are
ISO; amounts are numbers. Conformity comes *with* the data, not instead of it: you decide
what is blocking. Parsing does **not** consume the monthly quota.

Details of every field, plus Markdown rendering (`POST /api/v1/markdown`) and usage
counters (`GET /api/v1/me/usage`), in [references/api.md](references/api.md) and
[references/facturx.md](references/facturx.md).

## Things an agent gets wrong without being told

- **Errors are always JSON**: `{ "error": "<stable_code>", "message": "<for humans>" }`.
  Branch on `error`, show `message`. Codes and what to do about them: table below.
- **`Accept: application/json`** switches the render endpoints from binary PDF to base64
  JSON. Without it, read the body as bytes and the `X-Render-Ms` / `X-Pdfx-Warning` headers.
- **Templates and data may be JSON objects or JSON strings** — both are accepted.
- **Interpolation is `${path.to.value}`** resolved against `data`; a missing path renders
  empty with a warning. `$${…}` prints a literal `${…}`. `#PAGE#` / `#PAGES#` are page tokens.
- **Colors are hex without `#`** inside templates (`"2247C9"`); `options.theme` accepts both.
- **Lengths are points**: A4 is 595 × 842 pt, 1 mm ≈ 2.835 pt, usable width 481 pt with
  default margins. Table column widths must fit that width.
- **`legal_id`**: 9 digits = SIREN, 14 digits = SIRET. `country` is ISO 3166-1 alpha-2.
- **Quantities, prices and rates** may be numbers or decimal strings (`"890.00"`) when you
  need to control rounding.
- **Encryption is refused on Factur-X** (PDF/A): `password` gives `400 password_forbidden_for_facturx`.
- **A typed-invoice template uses PDFx's namespace** (`invoice.*`, `company.*`, `customer.*`,
  `items[]`, `total.*`, `payment.*`), not your own `data`. See facturx.md.
- **Greek and Cyrillic are not in the default font.** Declare `"fonts": ["Noto Sans"]` or
  `["Liberation Sans"]` in the template (or `options.fonts` for Markdown). Any Google Font
  name works too, fetched on first use.
- **Image URLs need `options.fetch_images: true`**; otherwise use `data:` URIs.
  `brand:logo` as an image value inserts the logo stored on the account.
- **Engine options that read server files** (`sign`, `stationery`, `attachments`,
  `font_dirs`) are never accepted from a call. Unknown option keys are ignored silently.

## Error codes

| Status | `error` | What to do |
|---|---|---|
| 400 | `missing_field` | Add the field named in `message` (`template`/`template_name`, `invoice`, `pdf`/`xml`…). |
| 400 | `invalid_template_json`, `invalid_data_json`, `invalid_invoice_json` | The field is a string but not valid JSON. |
| 400 | `payload_too_large` | Shrink the field (embed smaller images, split the document). |
| 400 | `password_forbidden_for_facturx` | Remove `options.password` — PDF/A cannot be encrypted. |
| 401 | `missing_api_key`, `invalid_api_key` | Set `PDFX_API_KEY`; the key may have been revoked. |
| 402 | `quota_exceeded` | Monthly plan limit reached; `message` states plan, limit and counter. Upgrade or wait for the 1st. |
| 403 | `account_disabled` | Contact support. |
| 404 | `unknown_template` | Pick a name from `GET /api/v1/templates`. |
| 422 | `render_failed` | The engine rejected the template or data; `message` quotes the offending fragment. |
| 422 | `not_an_invoice`, `no_invoice_attached` | Parse input is not an invoice, or the PDF carries no XML. |
| 429 | `rate_limited` | Back off; honour the `X-RateLimit-*` headers. |

## Reference files

- [references/api.md](references/api.md) — every endpoint, headers, options, quota, rate limit, usage payload.
- [references/template-model.md](references/template-model.md) — the JSON template: structure, options, elements, tables, flow control, QR/barcodes, fonts.
- [references/facturx.md](references/facturx.md) — the typed invoice, profiles, the "bring your own XML" form, the parsed-invoice shape.
- [references/examples.md](references/examples.md) — generate and parse in PHP, Python, Node.js, Ruby, Go, C#, Java.
