"""Typed Goldin client for the Crawlora hosted API."""

from .platform import GoldinClient, AsyncGoldinClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = GoldinClient
AsyncClient = AsyncGoldinClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Goldin'
PLATFORM = 'goldin'
CONTRACT_REVISION = 'sha256:b5f6b8e813e513a9db0382302724d682949c9811ff403b06210b8f7998151eda'

__all__ = [
    "GoldinClient", "AsyncGoldinClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
