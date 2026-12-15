# Goldin clients for Crawlora

Official Crawlora client packages for the hosted Goldin API. Access 5 API endpoints covering collectible auctions, listing details, categories, search, and suggestions from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Goldin locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Goldin or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/goldin`](javascript/README.md)
- Python: [`crawlora-goldin`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-goldin`](go.mod)
- Ruby: [`crawlora-goldin`](ruby/README.md)
- Java: [`net.crawlora:crawlora-goldin:0.1.0`](java/README.md)
- PHP: [`crawlora/goldin`](php/README.md)
- Rust: [`crawlora-goldin`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 5 selected public Goldin API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/goldin/auctions` | `goldin-auctions` | List Goldin's full auction history |
| `GET` | `/goldin/categories` | `goldin-categories` | List Goldin's search filter enums |
| `GET` | `/goldin/listing` | `goldin-listing` | Get one Goldin lot's full public detail |
| `GET` | `/goldin/search` | `goldin-search` | Search Goldin's lot auction inventory |
| `GET` | `/goldin/suggest` | `goldin-suggest` | Get Goldin's search suggestions for a keyword |

## License

MIT. See [LICENSE](LICENSE).
