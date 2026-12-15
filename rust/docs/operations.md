# Crawlora Goldin Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| goldin | `goldin.auctions` | `goldin-auctions` | `GET /goldin/auctions` | `order` (query String enum{asc, desc}) | `ApiKeyAuth` | `GoldinAuctionsResponse` |  |
| goldin | `goldin.categories` | `goldin-categories` | `GET /goldin/categories` | `auction_type` (query String enum{Auction, Fixed_Price}) | `ApiKeyAuth` | `GoldinCategoriesResponse` |  |
| goldin | `goldin.listing` | `goldin-listing` | `GET /goldin/listing` | `slug` (query String required) | `ApiKeyAuth` | `GoldinListingResponse` |  |
| goldin | `goldin.search` | `goldin-search` | `GET /goldin/search` | `auction_type` (query String enum{Auction, Fixed_Price})<br>`keyword` (query String)<br>`category` (query String)<br>`sub_category` (query String)<br>`certification` (query String)<br>`item_type` (query String)<br>`auction_id` (query String)<br>`sort` (query String enum{Featured, Ending_Soonest, Highest_Bids, Lowest_Bids, Most_Bids, Least_Bids, Most_Recent_Bids, Highest_Lot_Number, Recently_Started, Recently_Created})<br>`page` (query i64)<br>`page_size` (query i64) | `ApiKeyAuth` | `GoldinSearchResponse` |  |
| goldin | `goldin.suggest` | `goldin-suggest` | `GET /goldin/suggest` | `keyword` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `GoldinSuggestResponse` |  |
