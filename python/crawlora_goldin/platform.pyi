from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelGoldinSuggestResponseDoc = TypedDict('ModelGoldinSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoldinSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoldinSuggestResponse = TypedDict('ModelGoldinSuggestResponse', {
    'extras': NotRequired[dict[str, Any]],
    'keyword': NotRequired[str],
    'suggestions': NotRequired[list[str]],
    'total': NotRequired[int],
}, total=False)

ModelGoldinSearchResponseDoc = TypedDict('ModelGoldinSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoldinSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoldinSearchResponse = TypedDict('ModelGoldinSearchResponse', {
    'auction_type': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'lots': NotRequired[list[ModelGoldinSearchLot]],
    'page': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelGoldinSearchLot = TypedDict('ModelGoldinSearchLot', {
    'allow_offers': NotRequired[bool],
    'auction_id': NotRequired[str],
    'auction_type': NotRequired[str],
    'buyer_premium': NotRequired[float],
    'current_price': NotRequired[int],
    'end_time': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'final_price': NotRequired[int],
    'image_url': NotRequired[str],
    'lot_id': NotRequired[str],
    'lot_number': NotRequired[int],
    'min_bid_price': NotRequired[int],
    'number_of_bids': NotRequired[int],
    'reserve_amount': NotRequired[float],
    'slug': NotRequired[str],
    'sold_at': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelGoldinListingResponseDoc = TypedDict('ModelGoldinListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoldinListingResult],
    'msg': NotRequired[str],
}, total=False)

ModelGoldinListingResult = TypedDict('ModelGoldinListingResult', {
    'allow_offers': NotRequired[bool],
    'auction_id': NotRequired[str],
    'auction_name': NotRequired[str],
    'auction_type': NotRequired[str],
    'buyer_premium': NotRequired[float],
    'category': NotRequired[str],
    'current_price': NotRequired[int],
    'description': NotRequired[str],
    'end_time': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'final_price': NotRequired[int],
    'grading_company': NotRequired[str],
    'images': NotRequired[list[str]],
    'item_type': NotRequired[str],
    'lot_id': NotRequired[str],
    'lot_number': NotRequired[int],
    'min_bid_price': NotRequired[int],
    'next_lot': NotRequired[ModelGoldinListingLotRef],
    'number_of_bids': NotRequired[int],
    'number_of_views': NotRequired[int],
    'previous_lot': NotRequired[ModelGoldinListingLotRef],
    'reserve_amount': NotRequired[float],
    'serial_number': NotRequired[str],
    'slug': NotRequired[str],
    'sold_at': NotRequired[str],
    'source_url': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'sub_category': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelGoldinListingLotRef = TypedDict('ModelGoldinListingLotRef', {
    'lot_number': NotRequired[int],
    'slug': NotRequired[str],
}, total=False)

ModelGoldinCategoriesResponseDoc = TypedDict('ModelGoldinCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoldinCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoldinCategoriesResponse = TypedDict('ModelGoldinCategoriesResponse', {
    'auction_type': NotRequired[str],
    'auctions': NotRequired[list[ModelGoldinAuction]],
    'category': NotRequired[list[str]],
    'certification': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'item_type': NotRequired[list[str]],
    'sort': NotRequired[list[str]],
    'sub_category': NotRequired[list[str]],
}, total=False)

ModelGoldinAuction = TypedDict('ModelGoldinAuction', {
    'id': NotRequired[str],
    'lot_count': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelGoldinAuctionsResponseDoc = TypedDict('ModelGoldinAuctionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoldinAuctionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoldinAuctionsResponse = TypedDict('ModelGoldinAuctionsResponse', {
    'auctions': NotRequired[list[ModelGoldinAuctionListing]],
    'extras': NotRequired[dict[str, Any]],
    'total': NotRequired[int],
}, total=False)

ModelGoldinAuctionListing = TypedDict('ModelGoldinAuctionListing', {
    'buyer_premium': NotRequired[float],
    'end_time': NotRequired[str],
    'extended_bidding_status': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

GoldinAuctionsResponse = ModelGoldinAuctionsResponseDoc
GoldinAuctionsParams = TypedDict('GoldinAuctionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'order': NotRequired[Literal['asc', 'desc']],
}, total=False)

GoldinCategoriesResponse = ModelGoldinCategoriesResponseDoc
GoldinCategoriesParams = TypedDict('GoldinCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'auction_type': NotRequired[Literal['Auction', 'Fixed_Price']],
}, total=False)

GoldinListingResponse = ModelGoldinListingResponseDoc
GoldinListingParams = TypedDict('GoldinListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

GoldinSearchResponse = ModelGoldinSearchResponseDoc
GoldinSearchParams = TypedDict('GoldinSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'auction_type': NotRequired[Literal['Auction', 'Fixed_Price']],
    'keyword': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'certification': NotRequired[str],
    'item_type': NotRequired[str],
    'auction_id': NotRequired[str],
    'sort': NotRequired[Literal['Featured', 'Ending_Soonest', 'Highest_Bids', 'Lowest_Bids', 'Most_Bids', 'Least_Bids', 'Most_Recent_Bids', 'Highest_Lot_Number', 'Recently_Started', 'Recently_Created']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

GoldinSuggestResponse = ModelGoldinSuggestResponseDoc
GoldinSuggestParams = TypedDict('GoldinSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

class GoldinGroup:
    @overload
    def auctions(self, **params: Unpack[GoldinAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def auctions(self, **params: Unpack[GoldinAuctionsTextResponseParams]) -> str: ...
    @overload
    def auctions(self, **params: Unpack[GoldinAuctionsDefaultParams]) -> GoldinAuctionsResponse: ...
    @overload
    def categories(self, **params: Unpack[GoldinCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[GoldinCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[GoldinCategoriesDefaultParams]) -> GoldinCategoriesResponse: ...
    @overload
    def listing(self, **params: Unpack[GoldinListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[GoldinListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[GoldinListingDefaultParams]) -> GoldinListingResponse: ...
    @overload
    def search(self, **params: Unpack[GoldinSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[GoldinSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[GoldinSearchDefaultParams]) -> GoldinSearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[GoldinSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[GoldinSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[GoldinSuggestDefaultParams]) -> GoldinSuggestResponse: ...

OperationId = Literal[
    'goldin-auctions',
    'goldin-categories',
    'goldin-listing',
    'goldin-search',
    'goldin-suggest',
]

class CrawloraClient:
    goldin: GoldinGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goldin-auctions'],
        params: GoldinAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoldinAuctionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goldin-categories'],
        params: GoldinCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoldinCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goldin-listing'],
        params: GoldinListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoldinListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goldin-search'],
        params: GoldinSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoldinSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goldin-suggest'],
        params: GoldinSuggestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoldinSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['goldin-auctions'],
        params: GoldinAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoldinAuctionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goldin-categories'],
        params: GoldinCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoldinCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goldin-listing'],
        params: GoldinListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoldinListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goldin-search'],
        params: GoldinSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoldinSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goldin-suggest'],
        params: GoldinSuggestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoldinSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class GoldinClient(CrawloraClient):
    def __enter__(self) -> GoldinClient: ...
    @overload
    def auctions(self, **params: Unpack[GoldinAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def auctions(self, **params: Unpack[GoldinAuctionsTextResponseParams]) -> str: ...
    @overload
    def auctions(self, **params: Unpack[GoldinAuctionsDefaultParams]) -> GoldinAuctionsResponse: ...
    @overload
    def categories(self, **params: Unpack[GoldinCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[GoldinCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[GoldinCategoriesDefaultParams]) -> GoldinCategoriesResponse: ...
    @overload
    def listing(self, **params: Unpack[GoldinListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[GoldinListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[GoldinListingDefaultParams]) -> GoldinListingResponse: ...
    @overload
    def search(self, **params: Unpack[GoldinSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[GoldinSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[GoldinSearchDefaultParams]) -> GoldinSearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[GoldinSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[GoldinSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[GoldinSuggestDefaultParams]) -> GoldinSuggestResponse: ...

class AsyncGoldinClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncGoldinClient: ...
    goldin: _AsyncGoldinGroup
    @overload
    async def auctions(self, **params: Unpack[GoldinAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def auctions(self, **params: Unpack[GoldinAuctionsTextResponseParams]) -> str: ...
    @overload
    async def auctions(self, **params: Unpack[GoldinAuctionsDefaultParams]) -> GoldinAuctionsResponse: ...
    @overload
    async def categories(self, **params: Unpack[GoldinCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[GoldinCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[GoldinCategoriesDefaultParams]) -> GoldinCategoriesResponse: ...
    @overload
    async def listing(self, **params: Unpack[GoldinListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[GoldinListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[GoldinListingDefaultParams]) -> GoldinListingResponse: ...
    @overload
    async def search(self, **params: Unpack[GoldinSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[GoldinSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[GoldinSearchDefaultParams]) -> GoldinSearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[GoldinSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[GoldinSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[GoldinSuggestDefaultParams]) -> GoldinSuggestResponse: ...

class _AsyncGoldinGroup:
    @overload
    async def auctions(self, **params: Unpack[GoldinAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def auctions(self, **params: Unpack[GoldinAuctionsTextResponseParams]) -> str: ...
    @overload
    async def auctions(self, **params: Unpack[GoldinAuctionsDefaultParams]) -> GoldinAuctionsResponse: ...
    @overload
    async def categories(self, **params: Unpack[GoldinCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[GoldinCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[GoldinCategoriesDefaultParams]) -> GoldinCategoriesResponse: ...
    @overload
    async def listing(self, **params: Unpack[GoldinListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[GoldinListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[GoldinListingDefaultParams]) -> GoldinListingResponse: ...
    @overload
    async def search(self, **params: Unpack[GoldinSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[GoldinSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[GoldinSearchDefaultParams]) -> GoldinSearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[GoldinSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[GoldinSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[GoldinSuggestDefaultParams]) -> GoldinSuggestResponse: ...

GoldinAuctionsDefaultParams = TypedDict('GoldinAuctionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'order': NotRequired[Literal['asc', 'desc']],
}, total=False)

GoldinAuctionsTextResponseParams = TypedDict('GoldinAuctionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'order': NotRequired[Literal['asc', 'desc']],
}, total=False)

GoldinAuctionsStreamParams = TypedDict('GoldinAuctionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'order': NotRequired[Literal['asc', 'desc']],
}, total=False)

GoldinCategoriesDefaultParams = TypedDict('GoldinCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'auction_type': NotRequired[Literal['Auction', 'Fixed_Price']],
}, total=False)

GoldinCategoriesTextResponseParams = TypedDict('GoldinCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'auction_type': NotRequired[Literal['Auction', 'Fixed_Price']],
}, total=False)

GoldinCategoriesStreamParams = TypedDict('GoldinCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'auction_type': NotRequired[Literal['Auction', 'Fixed_Price']],
}, total=False)

GoldinListingDefaultParams = TypedDict('GoldinListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

GoldinListingTextResponseParams = TypedDict('GoldinListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

GoldinListingStreamParams = TypedDict('GoldinListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

GoldinSearchDefaultParams = TypedDict('GoldinSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'auction_type': NotRequired[Literal['Auction', 'Fixed_Price']],
    'keyword': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'certification': NotRequired[str],
    'item_type': NotRequired[str],
    'auction_id': NotRequired[str],
    'sort': NotRequired[Literal['Featured', 'Ending_Soonest', 'Highest_Bids', 'Lowest_Bids', 'Most_Bids', 'Least_Bids', 'Most_Recent_Bids', 'Highest_Lot_Number', 'Recently_Started', 'Recently_Created']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

GoldinSearchTextResponseParams = TypedDict('GoldinSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'auction_type': NotRequired[Literal['Auction', 'Fixed_Price']],
    'keyword': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'certification': NotRequired[str],
    'item_type': NotRequired[str],
    'auction_id': NotRequired[str],
    'sort': NotRequired[Literal['Featured', 'Ending_Soonest', 'Highest_Bids', 'Lowest_Bids', 'Most_Bids', 'Least_Bids', 'Most_Recent_Bids', 'Highest_Lot_Number', 'Recently_Started', 'Recently_Created']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

GoldinSearchStreamParams = TypedDict('GoldinSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'auction_type': NotRequired[Literal['Auction', 'Fixed_Price']],
    'keyword': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'certification': NotRequired[str],
    'item_type': NotRequired[str],
    'auction_id': NotRequired[str],
    'sort': NotRequired[Literal['Featured', 'Ending_Soonest', 'Highest_Bids', 'Lowest_Bids', 'Most_Bids', 'Least_Bids', 'Most_Recent_Bids', 'Highest_Lot_Number', 'Recently_Started', 'Recently_Created']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

GoldinSuggestDefaultParams = TypedDict('GoldinSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

GoldinSuggestTextResponseParams = TypedDict('GoldinSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

GoldinSuggestStreamParams = TypedDict('GoldinSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)
