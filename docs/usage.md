# Goldin API endpoint reference and client usage

This reference lists all 5 public Goldin API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/goldin`, `crawlora-goldin`, and `crawlora-goldin` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Goldin locally; Crawlora is independent from and not endorsed by Goldin or its owners.

The package tracks the public API contract revision `sha256:b5f6b8e813e513a9db0382302724d682949c9811ff403b06210b8f7998151eda` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `goldin`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `auctions` | `auctions` | `goldin.auctions` | `GET /goldin/auctions` | `order` (query, optional; values: `asc`, `desc`) | List Goldin's full auction history |
| `categories` | `categories` | `goldin.categories` | `GET /goldin/categories` | `auction_type` (query, optional; values: `Auction`, `Fixed_Price`) | List Goldin's search filter enums |
| `listing` | `listing` | `goldin.listing` | `GET /goldin/listing` | `slug` (query, required) | Get one Goldin lot's full public detail |
| `search` | `search` | `goldin.search` | `GET /goldin/search` | `auction_type` (query, optional; values: `Auction`, `Fixed_Price`), `keyword` (query, optional), `category` (query, optional), `sub_category` (query, optional), `certification` (query, optional), `item_type` (query, optional), `auction_id` (query, optional), `sort` (query, optional; values: `Featured`, `Ending_Soonest`, `Highest_Bids`, `Lowest_Bids`, `Most_Bids`, `Least_Bids`, `Most_Recent_Bids`, `Highest_Lot_Number`, `Recently_Started`, `Recently_Created`), `page` (query, optional), `page_size` (query, optional) | Search Goldin's lot auction inventory |
| `suggest` | `suggest` | `goldin.suggest` | `GET /goldin/suggest` | `keyword` (query, optional), `limit` (query, optional) | Get Goldin's search suggestions for a keyword |

## Client forms

- JavaScript: import `GoldinClient` (also exported as `Client`) from `@crawlora-org/goldin`; use `new GoldinClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `GoldinClient` (also exported as `Client`) from `crawlora_goldin`; use `with GoldinClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncGoldinClient`, used with `async with` and `await`.
- Rust: add `crawlora-goldin` with Cargo; import `Client` and the generated operation parameter struct, then call `client.goldin.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-goldin/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
