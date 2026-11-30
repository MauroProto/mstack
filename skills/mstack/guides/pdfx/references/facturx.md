# Factur-X with PDFx

Factur-X (and its German twin ZUGFeRD) is a PDF/A-3 with an EN 16931 CII XML attached.
PDFx builds both from a typed `invoice`, or embeds an XML you composed. The reverse call
reads Factur-X, ZUGFeRD and UBL (Peppol BIS 3.0) into one stable JSON object.

## The typed invoice (`POST /api/v1/facturx`, field `invoice`)

Required: `number`, `issue_date`, `seller`, `buyer`, `lines`.

| Field | Notes |
|---|---|
| `number` | Invoice number, e.g. `F-2026-0042` |
| `issue_date`, `due_date` | ISO dates (`2026-09-04`) |
| `currency` | Default `EUR` |
| `type_code` | `380` invoice (default), `381` credit note |
| `seller`, `buyer` | Party objects, below |
| `lines[]` | Line objects, below |
| `charges[]` | Document-level charges: `reason`, `amount`, `vat_rate` |
| `payment_terms` | Free text, e.g. `Net 30` |
| `buyer_reference` | BT-10, often required by public-sector buyers |

**Party** (`seller` / `buyer`): `name` (required), `address_line`, `postcode`, `city`,
`country` (ISO 3166-1 alpha-2, e.g. `FR`), `vat_id` (`FR12345678901`), `legal_id`
(9 digits = SIREN, 14 digits = SIRET; spaces allowed), `email`, `iban`, `bic`.
A seller `iban` makes the `payment.*` block available to the template (SEPA QR).

**Line**: `name` (required), `description`, `quantity` (required), `unit_price` (required),
`vat_rate`, `unit` (UN/ECE code, e.g. `C62` = piece, `HUR` = hour, `DAY`).
`quantity`, `unit_price`, `vat_rate` and `amount` accept a number **or a decimal string**
(`"890.00"`) when rounding must be controlled.

Totals, VAT per rate and the CII XML are computed by PDFx. Output is PDF/A-3b; encryption
is refused.

### Profiles

`options.profile`: `minimum`, `basicwl`, `basic`, `en16931` (default), `extended`.
Use `en16931` unless the recipient asks otherwise.

### Data exposed to the template

With a typed invoice, PDFx builds the template data itself. A template used with
`/api/v1/facturx` + `invoice` must read **this** namespace, not your own `data`:

| Path | Content |
|---|---|
| `invoice.*` | `number`, `created_at`, `due_date`, `due_amount`, `payment_terms`, `type_code`, `type_label` (invoice or credit note) |
| `company.*`, `customer.*` | Seller and buyer: `name`, `address`, `zipcode`, `city`, `country`, `phone`, `vat_number`, `registration` (SIREN or SIRET) |
| `items[]` | The lines, with computed amounts |
| `discounts[]`, `charges[]` | Document-level allowances and charges: `reason`, `amount`, `percent` |
| `total.*` | `amount` (sum of lines), `discount`, `charges`, `taxable` (net basis), `vat`, `due_amount` |
| `payment.*` | When the seller has an `iban`: `name`, `iban`, `bic`, `amount`, `currency`, `remittance` — ready for a `qr` element of kind `epc` |
| `infos.text` | The invoice `note` |

The per-rate VAT breakdown is **not** exposed. A template that must print it (like
`invoice_compliant`) uses the second form.

## Bring your own XML (`xml` + `data`)

```json
{ "template_name": "invoice_compliant", "xml": "<?xml version=\"1.0\"…", "data": { … } }
```

`xml` is your CII document; it is validated and embedded as is. `data` feeds the template
with whatever your layout needs (including VAT per rate). `GET /api/v1/templates/invoice_compliant`
returns a working `data` + `xml` pair to start from.

## Reading an invoice (`POST /api/v1/facturx/parse`)

Send `{ "pdf": "<base64>" }` or `{ "xml": "<plain XML>" }`. The XML is extracted from the
PDF for you, even when the attachment is compressed. UBL arrives as XML (that is how Peppol
delivers it); inside a PDF only CII is embedded in practice.

Response:

```json
{
  "invoice": {
    "number": "MI-2025-0184", "issue_date": "2025-11-28", "type_code": "380", "currency": "EUR",
    "seller": { "name": "…", "legal_id": "…", "vat_id": "FR75512345679", "email": null,
                "address": { "line1": "…", "line2": null, "postcode": "75001", "city": "Paris", "country": "FR" } },
    "buyer":  { … same shape … },
    "buyer_reference": null, "delivery_date": null,
    "payment": { "due_date": "2025-12-28", "iban": null, "means_code": "30", "reference": null },
    "lines":  [ { "id": "1", "name": "…", "description": null, "quantity": 2, "unit_price": 480, "vat_rate": 20, "net_amount": 960 } ],
    "taxes":  [ { "rate": 20, "base": 1830, "amount": 366, "category": "S", "exemption_reason": null } ],
    "totals": { "line_total": 2052, "charge_total": 0, "allowance_total": 0, "tax_basis": 2052,
                "tax_total": 378.21, "grand_total": 2430.21, "prepaid": 0, "due_payable": 2430.21 },
    "notes":  [ "…" ]
  },
  "syntax": "CII",
  "profile": "EN 16931",
  "conformity": { "ok": true, "missing": [ { "bt": "BT-10", "label": "Buyer reference" } ], "warnings": [] },
  "source": "pdf"
}
```

Rules that hold on every answer:

- **Absent fields are `null`, never omitted.** Dates are ISO even when the CII wrote `YYYYMMDD`.
  Amounts are numbers, not strings.
- `syntax` says what was read (`CII` or `UBL`); both syntaxes yield the same object.
- `conformity` is returned **with** the data, not instead of it. `missing[]` lists the
  EN 16931 business terms (`bt`) that are absent. An imperfect invoice usually still
  processes; you decide what is blocking.
- Only content that is not an invoice is refused (`422 not_an_invoice`), or a PDF with no
  XML attached (`422 no_invoice_attached`).
- **Parsing does not consume the monthly quota.**

For a one-off check without code, https://pdfx.fr/outils/facturx does the same job in the
browser.
