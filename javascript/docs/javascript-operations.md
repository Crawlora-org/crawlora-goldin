# Crawlora Goldin JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| goldin | `goldin.auctions` | `goldin-auctions` | `GET /goldin/auctions` | `order` (query "asc" \| "desc") | `ApiKeyAuth` | `GoldinAuctionsResponse` |  |
| goldin | `goldin.categories` | `goldin-categories` | `GET /goldin/categories` | `auction_type` (query "Auction" \| "Fixed_Price") | `ApiKeyAuth` | `GoldinCategoriesResponse` |  |
| goldin | `goldin.listing` | `goldin-listing` | `GET /goldin/listing` | `slug` (query string required) | `ApiKeyAuth` | `GoldinListingResponse` |  |
| goldin | `goldin.search` | `goldin-search` | `GET /goldin/search` | `auction_type` (query "Auction" \| "Fixed_Price")<br>`keyword` (query string)<br>`category` (query string)<br>`sub_category` (query string)<br>`certification` (query string)<br>`item_type` (query string)<br>`auction_id` (query string)<br>`sort` (query "Featured" \| "Ending_Soonest" \| "Highest_Bids" \| "Lowest_Bids" \| "Most_Bids" \| "Least_Bids" \| "Most_Recent_Bids" \| "Highest_Lot_Number" \| "Recently_Started" \| "Recently_Created")<br>`page` (query number)<br>`page_size` (query number) | `ApiKeyAuth` | `GoldinSearchResponse` |  |
| goldin | `goldin.suggest` | `goldin-suggest` | `GET /goldin/suggest` | `keyword` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `GoldinSuggestResponse` |  |
