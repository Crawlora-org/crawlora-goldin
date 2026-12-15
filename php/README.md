# Crawlora Goldin API client for PHP (`crawlora/goldin`)

This PHP package calls Crawlora's hosted Goldin API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering collectible auctions, listing details, categories, search, and suggestions. It does not call or scrape Goldin directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-php-pricing)

## Install

```sh
composer require crawlora/goldin
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Goldin\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("goldin-search", ['keyword' => 'Jordan']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 5 API operations.

## Supported Goldin API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-goldin/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/goldin/auctions` | `goldin-auctions` | List Goldin's full auction history |
| `GET` | `/goldin/categories` | `goldin-categories` | List Goldin's search filter enums |
| `GET` | `/goldin/listing` | `goldin-listing` | Get one Goldin lot's full public detail |
| `GET` | `/goldin/search` | `goldin-search` | Search Goldin's lot auction inventory |
| `GET` | `/goldin/suggest` | `goldin-suggest` | Get Goldin's search suggestions for a keyword |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goldin-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-goldin). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-goldin/blob/main/docs/usage.md).
