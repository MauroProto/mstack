# PDFx API reference

Base URL `https://pdfx.fr/api/v1`. Request bodies are JSON. Render responses are binary
`application/pdf` by default, or JSON when the request carries `Accept: application/json`.
OpenAPI 3.1 contract: `https://pdfx.fr/openapi.json` (checked against the live route table
by the service's own test suite, in both directions).

## Authentication and limits

Create a key in the dashboard (https://pdfx.fr/dashboard/api_keys); it is displayed once.
Send it in one of:

```
Authorization: Bearer pdfx_…
X-Api-Key: pdfx_…
```

| Limit | Value |
|---|---|
| Requests per minute, per key | 60 — above it, `429 rate_limited` with `X-RateLimit-*` headers |
| Documents per month, free plan | 200 — above it, `402 quota_exceeded` on the three render endpoints |
| Paid plans | starter 1 000 / studio 5 000 / editeur 25 000 documents per month; volume on quote (https://pdfx.fr/tarifs) |

A document counts when a render **succeeds**, whatever its kind, from the 1st to the last
day of the month. Failed calls do not count. **Parsing never counts.** `GET /api/v1/me/usage`
stays available once the quota is reached.

## Endpoints

| Method | Path | Auth | Purpose |
|---|---|---|---|
| POST | /api/v1/pdf | key | JSON template + data → PDF |
| POST | /api/v1/facturx | key | Typed invoice (or your own CII XML) → PDF/A-3b with Factur-X embedded |
| POST | /api/v1/facturx/parse | key | Received invoice (PDF or XML, CII or UBL) → JSON |
| POST | /api/v1/markdown | key | Markdown → laid-out PDF |
| GET | /api/v1/templates | public | Catalog of starter templates |
| GET | /api/v1/templates/{name} | public | One template with its sample data |
| GET | /api/v1/me/usage | key | Plan, monthly counter, per-kind statistics, last 30 days |

### POST /api/v1/pdf

Body (`template` **or** `template_name`, one of the two):

```json
{
  "template": { "content": [ { "type": "paragraph", "value": "Hello ${name}" } ] },
  "data": { "name": "Marie" },
  "options": { "title": "Hello" },
  "filename": "hello.pdf"
}
```

`template` and `data` may be JSON objects or JSON-encoded strings. Use
`"template_name": "invoice"` to render a catalog template.

Response: `application/pdf` with headers `X-Render-Ms` and, when relevant, `X-Pdfx-Warning`;
or, with `Accept: application/json`:

```json
{ "pdf": "<base64>", "bytes": 12345, "render_ms": 4, "warnings": [] }
```

`warnings` is always present, usually empty. It reports characters **dropped** because the
font lacks them (they are removed, not replaced by a box) and names a family that covers
them. Greek and Cyrillic need `"fonts": ["Liberation Sans"]` or `["Noto Sans"]`.

### POST /api/v1/facturx

Two forms.

**Typed invoice** — `invoice` describes seller, buyer and lines; totals, VAT and the CII
XML are computed. Full field list in `facturx.md`.

```json
{
  "template_name": "invoice_compliant",
  "invoice": {
    "number": "F-2026-0042", "issue_date": "2026-09-04", "due_date": "2026-10-04",
    "currency": "EUR", "type_code": "380",
    "seller": { "name": "Meridian SAS", "address_line": "12 rue des Lilas", "postcode": "69003",
                "city": "Lyon", "country": "FR", "vat_id": "FR12345678901",
                "legal_id": "512 345 679 00017", "iban": "FR76…", "bic": "AGRIFRPP" },
    "buyer":  { "name": "Client SARL", "address_line": "8 avenue de la Gare", "postcode": "75010",
                "city": "Paris", "country": "FR" },
    "lines": [
      { "name": "Consulting", "quantity": 3, "unit_price": 450, "vat_rate": 20 },
      { "name": "Annual licence", "quantity": 1, "unit_price": "890.00", "vat_rate": 20 }
    ],
    "charges": [ { "reason": "Shipping", "amount": "20.00", "vat_rate": 20 } ],
    "payment_terms": "Net 30"
  },
  "options": { "profile": "en16931" }
}
```

**Bring your own XML** — `xml` holds your CII, `data` feeds the template. Needed when the
template must print a per-rate VAT breakdown (the typed form does not expose it).

Profiles (`options.profile`): `minimum`, `basicwl`, `basic`, `en16931` (default),
`extended`. Encryption is refused: `400 password_forbidden_for_facturx`.

### POST /api/v1/facturx/parse

```json
{ "pdf": "<base64 of the PDF>" }
{ "xml": "<?xml … CII or UBL …>" }
```

Returns the parsed invoice (shape in `facturx.md`), `syntax` (`CII` or `UBL`), `profile`
(e.g. `EN 16931`, `Peppol BIS 3.0`), `conformity` (`ok`, `missing[]` with `bt` + `label`,
`warnings[]`) and `source` (`pdf` or `xml`). Credit notes are recognised like invoices.
Only non-invoices are refused (`422 not_an_invoice`) or PDFs without an attached XML
(`422 no_invoice_attached`).

### POST /api/v1/markdown

```json
{ "markdown": "# Minutes\n\nMeeting of 4 September…", "filename": "minutes.pdf",
  "options": { "fonts": ["Open Sans"] } }
```

For Markdown the font family goes in `options.fonts` (for templates it is the template's
own `fonts` field).

### GET /api/v1/templates and /api/v1/templates/{name}

Public, no key. The list returns `{ "templates": [ { "name", "label", "kind" } ] }` with
`kind` = `pdf` or `facturx`. Catalog names:

| name | kind | what it is |
|---|---|---|
| `invoice` | pdf | Invoice, starter |
| `invoice_minimal` | pdf | Minimal invoice |
| `invoice_subscription` | pdf | Subscription invoice with a chart |
| `facture` | facturx | Factur-X invoice driven by the typed `invoice` |
| `invoice_compliant` | facturx | EN 16931-compliant invoice (Factur-X), with per-rate VAT via the XML form |
| `credit_note` | pdf | Credit note |
| `quote` | pdf | Quote, starter |
| `quote_options` | pdf | Quote with tick-box options |
| `quote_sections` | pdf | Quote by sections with subtotals |
| `receipt` | pdf | Receipt |
| `statement` | pdf | Account statement |
| `report` | pdf | Report |
| `letter` | pdf | Letter |

`/api/v1/templates/{name}` returns `{ "name", "label", "kind", "template", "data" }` and,
for `facturx` entries, `"invoice"` (the typed invoice) and `"xml"` (the CII). Copy the pair
into a call as is, then replace the data. Unknown name: `404 unknown_template`.

### GET /api/v1/me/usage

```json
{
  "user": { "email": "…", "plan": "free", "plan_name": "Gratuit", "display_name": "…" },
  "month": { "documents": 12, "limit": 200, "remaining": 188, "over": false },
  "summary": { "by_kind": { "pdf": { "n": 12, "ms": 840, "bytes": 1620000 } }, "total": { "n": 12, "ms": 840, "bytes": 1620000 }, "errors": 1 },
  "daily": [ { "day": "2026-09-04", "n": 3, "ms": 210 } ]
}
```

`month.limit` is `-1` when the plan has no cap.

## `options` (render endpoints)

| Key | Effect |
|---|---|
| `title`, `author`, `subject` | PDF metadata |
| `theme` | Recolors the template before rendering. Keys `accent`, `accent_deep`, `ink`, `muted`, `rule`, `wash`, hex with or without `#`. Missing keys keep the default palette; a palette saved on the account applies underneath, colour by colour. |
| `profile` | Factur-X profile, see above |
| `fetch_images` | `false` by default; set `true` to allow `http(s)` image URLs in the template |
| `password`, `owner_password`, `permissions` | Encryption — refused on Factur-X |
| `pdfa` | PDF/A output for plain PDFs |
| `fonts` | Markdown only: the font family |

Any other key is ignored. Options that read server files (`sign`, `stationery`,
`attachments`, `font_dirs`) are never accepted from a call.

## Account identity

A palette and a logo saved on the account (dashboard → Identité visuelle) apply to every
render. The logo is placed by the template: use the token `brand:logo` as an image value —
`{ "type": "image", "value": "brand:logo", "width": 120, "alt": "Logo" }`. Without a saved
logo the token becomes a transparent pixel, so a shared template does not break.

## Errors

Always JSON: `{ "error": "code", "message": "…" }`.

| Status | Code | Cause |
|---|---|---|
| 400 | `missing_field` | A required field is missing. |
| 400 | `invalid_template_json`, `invalid_data_json`, `invalid_invoice_json` | The field is not valid JSON. |
| 400 | `payload_too_large` | A field exceeds the allowed size. |
| 400 | `password_forbidden_for_facturx` | Encryption requested on a PDF/A. |
| 401 | `missing_api_key`, `invalid_api_key` | Key absent, unknown or revoked. |
| 402 | `quota_exceeded` | Monthly plan limit reached; the message states plan, limit and counter. |
| 403 | `account_disabled` | The account is disabled. |
| 404 | `unknown_template` | Name not in the catalog. |
| 422 | `render_failed` | The engine rejected the template or data; the message gives details. |
| 422 | `not_an_invoice`, `no_invoice_attached` | Parse input is not an invoice / the PDF carries none. |
| 429 | `rate_limited` | Too many requests for this key. |

## Privacy

Template and data are used for the render, then dropped: nothing on disk, nothing in a
database, no document kept after the response. Each call leaves five counters (kind,
status, render time, size, date). When a render fails, the engine message is kept with them
so the template can be fixed — it may quote the offending fragment, so keep secrets out of
templates. Uploaded fonts are kept, that is their purpose.
