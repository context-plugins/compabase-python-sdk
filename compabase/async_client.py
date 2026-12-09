from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.companies import AsyncCompanies
from .apis.financials import AsyncFinancials
from .apis.health import AsyncHealth
from .apis.news import AsyncNews
from .apis.persons import AsyncPersons
from .apis.registers import AsyncRegisters
from .apis.tenders import AsyncTenders
from .apis.usage import AsyncUsage
from .apis.watchlist import AsyncWatchlist
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseCompabaseClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncCompabaseClient(BaseCompabaseClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        api_key_auth: str | Callable[[], Awaitable[str]] | None = None,
        bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "CompabaseClient/1.0.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.0.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if api_key_auth is None:
            api_key_auth = os.environ.get("COMPABASE_API_KEY_AUTH", "").strip() or None
        if bearer_auth is None:
            bearer_auth = os.environ.get("COMPABASE_BEARER_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            api_key_auth=(
                AsyncApiKeyHeaderScheme("X-API-Key", api_key_auth)
                if api_key_auth is not None
                else UnconfiguredAuthScheme("api_key_auth")
            ),
            bearer_auth=(
                AsyncBearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
        )

    @cached_property
    def companies(self) -> AsyncCompanies:
        return AsyncCompanies(self._raw_client, self._server, self._auth)

    @cached_property
    def financials(self) -> AsyncFinancials:
        return AsyncFinancials(self._raw_client, self._server, self._auth)

    @cached_property
    def health(self) -> AsyncHealth:
        return AsyncHealth(self._raw_client, self._server)

    @cached_property
    def news(self) -> AsyncNews:
        return AsyncNews(self._raw_client, self._server, self._auth)

    @cached_property
    def persons(self) -> AsyncPersons:
        return AsyncPersons(self._raw_client, self._server, self._auth)

    @cached_property
    def registers(self) -> AsyncRegisters:
        return AsyncRegisters(self._raw_client, self._server, self._auth)

    @cached_property
    def tenders(self) -> AsyncTenders:
        return AsyncTenders(self._raw_client, self._server, self._auth)

    @cached_property
    def usage(self) -> AsyncUsage:
        return AsyncUsage(self._raw_client, self._server, self._auth)

    @cached_property
    def watchlist(self) -> AsyncWatchlist:
        return AsyncWatchlist(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncCompabaseClient
