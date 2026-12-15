# @crawlora-org/goldin — Goldin API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Goldin API.
It exposes 5 API endpoints for collectible auctions, listing details, categories, search, and suggestions through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-javascript-homepage). It does not run a browser or scrape Goldin locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Goldin or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-javascript-pricing)

## Install

```sh
npm install @crawlora-org/goldin
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { GoldinClient } from "@crawlora-org/goldin";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new GoldinClient({ apiKey });
const result1 = await client.search({ keyword: "Jordan" });
console.log(result1);
const result2 = await client.auctions({});
console.log(result2);
```

The client also exports `Client` as an alias for `GoldinClient`. Operation
methods are available directly in camelCase and through the `goldin`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-goldin/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-goldin/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Goldin API endpoints

This package exposes each route below as a direct method and through the `goldin` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-goldin/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/goldin/auctions` | `goldin-auctions` | List Goldin's full auction history |
| `GET` | `/goldin/categories` | `goldin-categories` | List Goldin's search filter enums |
| `GET` | `/goldin/listing` | `goldin-listing` | Get one Goldin lot's full public detail |
| `GET` | `/goldin/search` | `goldin-search` | Search Goldin's lot auction inventory |
| `GET` | `/goldin/suggest` | `goldin-suggest` | Get Goldin's search suggestions for a keyword |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
