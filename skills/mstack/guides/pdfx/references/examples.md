# Generate and parse — one snippet per language

Every example reads the key from `PDFX_API_KEY`, posts a typed invoice to
`POST /api/v1/facturx` (response body = the PDF, or a JSON error), then reads a received
PDF back through `POST /api/v1/facturx/parse`. Swap the URL to `/api/v1/pdf` with
`template_name` + `data` for a plain PDF. Longer versions: https://pdfx.fr/guides/facturx/{php|python|node|ruby|go|csharp|java}.

## curl

```bash
# PDF from a catalog template
curl -X POST https://pdfx.fr/api/v1/pdf -H "Authorization: Bearer $PDFX_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "template_name": "invoice", "data": { "invoice": { "number": "F-2026-0042" } } }' -o invoice.pdf

# Same, as base64 JSON (read warnings!)
curl -X POST https://pdfx.fr/api/v1/pdf -H "Authorization: Bearer $PDFX_API_KEY" \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{ "template_name": "invoice", "data": {} }' | jq '{bytes, render_ms, warnings}'

# Parse a received invoice
curl -X POST https://pdfx.fr/api/v1/facturx/parse -H "Authorization: Bearer $PDFX_API_KEY" \
  -H "Content-Type: application/json" -d "{ \"pdf\": \"$(base64 -w0 received.pdf)\" }" | jq .conformity
```

## Python (`requests`)

```python
import base64, os, requests

HEADERS = {"Authorization": "Bearer " + os.environ["PDFX_API_KEY"]}
invoice = {
    "number": "F-2026-0042", "issue_date": "2026-09-05", "currency": "EUR",
    "seller": {"name": "Meridian SAS", "vat_id": "FR12345678901", "country": "FR"},
    "buyer": {"name": "Client SARL", "country": "FR"},
    "lines": [{"name": "Consulting", "quantity": 3, "unit_price": 450, "vat_rate": 20}],
}
response = requests.post("https://pdfx.fr/api/v1/facturx", headers=HEADERS,
                         json={"template_name": "invoice_compliant", "invoice": invoice}, timeout=30)
if response.status_code != 200:
    raise RuntimeError(response.json())          # {"error": ..., "message": ...}
open("invoice.pdf", "wb").write(response.content)

with open("received.pdf", "rb") as handle:
    payload = {"pdf": base64.b64encode(handle.read()).decode()}
parsed = requests.post("https://pdfx.fr/api/v1/facturx/parse", headers=HEADERS, json=payload, timeout=30).json()
print(parsed["invoice"]["number"], parsed["invoice"]["totals"]["grand_total"], parsed["syntax"])
missing = parsed["conformity"]["missing"]
if missing:
    print("missing business terms:", [row["bt"] for row in missing])
```

## Node.js (native `fetch`, Node ≥ 18)

```js
import { readFile, writeFile } from "node:fs/promises";

const headers = { Authorization: "Bearer " + process.env.PDFX_API_KEY, "Content-Type": "application/json" };
const invoice = {
  number: "F-2026-0042", issue_date: "2026-09-05", currency: "EUR",
  seller: { name: "Meridian SAS", vat_id: "FR12345678901", country: "FR" },
  buyer: { name: "Client SARL", country: "FR" },
  lines: [{ name: "Consulting", quantity: 3, unit_price: 450, vat_rate: 20 }],
};
let response = await fetch("https://pdfx.fr/api/v1/facturx", {
  method: "POST", headers, body: JSON.stringify({ template_name: "invoice_compliant", invoice }),
});
if (!response.ok) throw new Error(await response.text());
await writeFile("invoice.pdf", Buffer.from(await response.arrayBuffer()));

const pdf = (await readFile("received.pdf")).toString("base64");
response = await fetch("https://pdfx.fr/api/v1/facturx/parse", { method: "POST", headers, body: JSON.stringify({ pdf }) });
const { invoice: read, syntax, conformity } = await response.json();
console.log(read.number, read.totals.grand_total, syntax, conformity.ok);
```

## PHP (cURL)

```php
<?php
$headers = ['Authorization: Bearer ' . getenv('PDFX_API_KEY'), 'Content-Type: application/json'];
function pdfx_post(string $url, array $body, array $headers): array {
    $ch = curl_init($url);
    curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true,
        CURLOPT_HTTPHEADER => $headers, CURLOPT_POSTFIELDS => json_encode($body)]);
    $out = curl_exec($ch);
    return [curl_getinfo($ch, CURLINFO_HTTP_CODE), $out];
}
$invoice = ['number' => 'F-2026-0042', 'issue_date' => '2026-09-05', 'currency' => 'EUR',
  'seller' => ['name' => 'Meridian SAS', 'vat_id' => 'FR12345678901', 'country' => 'FR'],
  'buyer'  => ['name' => 'Client SARL', 'country' => 'FR'],
  'lines'  => [['name' => 'Consulting', 'quantity' => 3, 'unit_price' => 450, 'vat_rate' => 20]]];
[$status, $pdf] = pdfx_post('https://pdfx.fr/api/v1/facturx',
    ['template_name' => 'invoice_compliant', 'invoice' => $invoice], $headers);
if ($status !== 200) { throw new RuntimeException($pdf); }   // { "error": ..., "message": ... }
file_put_contents('invoice.pdf', $pdf);

[$status, $json] = pdfx_post('https://pdfx.fr/api/v1/facturx/parse',
    ['pdf' => base64_encode(file_get_contents('received.pdf'))], $headers);
$parsed = json_decode($json, true);
printf("%s — %s %s (%s)\n", $parsed['invoice']['number'], $parsed['invoice']['totals']['grand_total'],
       $parsed['invoice']['currency'], $parsed['syntax']);
```

## Ruby (`net/http`)

```ruby
require "net/http"; require "json"; require "base64"

def pdfx_post(path, body)
  uri = URI("https://pdfx.fr/api/v1/#{path}")
  request = Net::HTTP::Post.new(uri, { "Authorization" => "Bearer " + ENV.fetch("PDFX_API_KEY"),
                                       "Content-Type" => "application/json" })
  request.body = JSON.dump(body)
  Net::HTTP.start(uri.host, uri.port, use_ssl: true) { |http| http.request(request) }
end

invoice = { number: "F-2026-0042", issue_date: "2026-09-05", currency: "EUR",
            seller: { name: "Meridian SAS", vat_id: "FR12345678901", country: "FR" },
            buyer:  { name: "Client SARL", country: "FR" },
            lines:  [{ name: "Consulting", quantity: 3, unit_price: 450, vat_rate: 20 }] }
response = pdfx_post("facturx", template_name: "invoice_compliant", invoice: invoice)
raise response.body unless response.code == "200"
File.binwrite("invoice.pdf", response.body)

parsed = JSON.parse(pdfx_post("facturx/parse", pdf: Base64.strict_encode64(File.binread("received.pdf"))).body)
puts "#{parsed['invoice']['number']} — #{parsed['invoice']['totals']['grand_total']} (#{parsed['syntax']})"
```

## Go (`net/http`)

```go
package main

import ("bytes"; "encoding/base64"; "encoding/json"; "fmt"; "io"; "net/http"; "os")

func pdfxPost(path string, body any) (int, []byte) {
	raw, _ := json.Marshal(body)
	request, _ := http.NewRequest("POST", "https://pdfx.fr/api/v1/"+path, bytes.NewReader(raw))
	request.Header.Set("Authorization", "Bearer "+os.Getenv("PDFX_API_KEY"))
	request.Header.Set("Content-Type", "application/json")
	response, err := http.DefaultClient.Do(request)
	if err != nil { panic(err) }
	defer response.Body.Close()
	out, _ := io.ReadAll(response.Body)
	return response.StatusCode, out
}

func main() {
	status, pdf := pdfxPost("facturx", map[string]any{
		"template_name": "invoice_compliant",
		"invoice": map[string]any{
			"number": "F-2026-0042", "issue_date": "2026-09-05", "currency": "EUR",
			"seller": map[string]any{"name": "Meridian SAS", "vat_id": "FR12345678901", "country": "FR"},
			"buyer":  map[string]any{"name": "Client SARL", "country": "FR"},
			"lines":  []any{map[string]any{"name": "Consulting", "quantity": 3, "unit_price": 450, "vat_rate": 20}},
		},
	})
	if status != 200 { panic(string(pdf)) }
	os.WriteFile("invoice.pdf", pdf, 0o600)

	received, _ := os.ReadFile("received.pdf")
	_, out := pdfxPost("facturx/parse", map[string]string{"pdf": base64.StdEncoding.EncodeToString(received)})
	var parsed struct {
		Syntax  string `json:"syntax"`
		Invoice struct {
			Number string `json:"number"`
			Totals struct{ GrandTotal float64 `json:"grand_total"` } `json:"totals"`
		} `json:"invoice"`
	}
	json.Unmarshal(out, &parsed)
	fmt.Println(parsed.Invoice.Number, parsed.Invoice.Totals.GrandTotal, parsed.Syntax)
}
```

## C# (`HttpClient`)

```csharp
using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;

using var http = new HttpClient();
http.DefaultRequestHeaders.Authorization =
    new AuthenticationHeaderValue("Bearer", Environment.GetEnvironmentVariable("PDFX_API_KEY"));

var invoice = new {
    number = "F-2026-0042", issue_date = "2026-09-05", currency = "EUR",
    seller = new { name = "Meridian SAS", vat_id = "FR12345678901", country = "FR" },
    buyer = new { name = "Client SARL", country = "FR" },
    lines = new[] { new { name = "Consulting", quantity = 3, unit_price = 450, vat_rate = 20 } }
};
var response = await http.PostAsync("https://pdfx.fr/api/v1/facturx",
    new StringContent(JsonSerializer.Serialize(new { template_name = "invoice_compliant", invoice }), Encoding.UTF8, "application/json"));
if (!response.IsSuccessStatusCode) throw new Exception(await response.Content.ReadAsStringAsync());
await File.WriteAllBytesAsync("invoice.pdf", await response.Content.ReadAsByteArrayAsync());

var pdf = Convert.ToBase64String(await File.ReadAllBytesAsync("received.pdf"));
response = await http.PostAsync("https://pdfx.fr/api/v1/facturx/parse",
    new StringContent(JsonSerializer.Serialize(new { pdf }), Encoding.UTF8, "application/json"));
using var parsed = JsonDocument.Parse(await response.Content.ReadAsStringAsync());
Console.WriteLine(parsed.RootElement.GetProperty("invoice").GetProperty("number").GetString());
```

## Java (`java.net.http`, Java ≥ 11)

```java
import java.net.URI;
import java.net.http.*;
import java.nio.file.*;
import java.util.Base64;

public class Pdfx {
  static HttpResponse<byte[]> post(String path, String body) throws Exception {
    HttpRequest request = HttpRequest.newBuilder(URI.create("https://pdfx.fr/api/v1/" + path))
        .header("Authorization", "Bearer " + System.getenv("PDFX_API_KEY"))
        .header("Content-Type", "application/json")
        .POST(HttpRequest.BodyPublishers.ofString(body)).build();
    return HttpClient.newHttpClient().send(request, HttpResponse.BodyHandlers.ofByteArray());
  }

  public static void main(String[] args) throws Exception {
    String body = """
        { "template_name": "invoice_compliant",
          "invoice": { "number": "F-2026-0042", "issue_date": "2026-09-05", "currency": "EUR",
            "seller": { "name": "Meridian SAS", "vat_id": "FR12345678901", "country": "FR" },
            "buyer":  { "name": "Client SARL", "country": "FR" },
            "lines":  [{ "name": "Consulting", "quantity": 3, "unit_price": 450, "vat_rate": 20 }] } }
        """;
    HttpResponse<byte[]> response = post("facturx", body);
    if (response.statusCode() != 200) throw new RuntimeException(new String(response.body()));
    Files.write(Path.of("invoice.pdf"), response.body());

    String pdf = Base64.getEncoder().encodeToString(Files.readAllBytes(Path.of("received.pdf")));
    System.out.println(new String(post("facturx/parse", "{\"pdf\":\"" + pdf + "\"}").body()));
  }
}
```
