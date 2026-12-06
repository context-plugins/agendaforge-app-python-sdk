from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    unwrap,
)
from ..errors.get_me_error import GetMeErrorBody, get_me_error_mapper
from ..models.api_v1_me_response import ApiV1MeResponse
from ..server.server import Server


class Connection:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectionWithRawResponse(client, server, auth)

    def get_me(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiV1MeResponse:
        """Auth test / connection label. Returns the organization the key is scoped to. Use this to verify a key before
        configuring an integration.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The organization the key is scoped to.

        Raises:
            ApiError: The API key is missing, malformed, invalid, expired, or revoked. The API key is valid but does not
                include the public_api scope. Create a key with the public_api scope in Settings > API Tokens. No such
                endpoint under /api/v1. The message lists the valid endpoints. The fixed window for this API key (120
                requests per minute) or IP (30 per minute, unauthenticated) is exhausted. Wait Retry-After seconds and
                retry. An unexpected server failure. The body still follows the JSON error contract; retry with
                exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_me(request_options=request_options))

    @property
    def with_raw_response(self) -> ConnectionWithRawResponse:
        return self._with_raw_response


class AsyncConnection:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectionWithRawResponse(client, server, auth)

    async def get_me(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> ApiV1MeResponse:
        """Auth test / connection label. Returns the organization the key is scoped to. Use this to verify a key before
        configuring an integration.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The organization the key is scoped to.

        Raises:
            ApiError: The API key is missing, malformed, invalid, expired, or revoked. The API key is valid but does not
                include the public_api scope. Create a key with the public_api scope in Settings > API Tokens. No such
                endpoint under /api/v1. The message lists the valid endpoints. The fixed window for this API key (120
                requests per minute) or IP (30 per minute, unauthenticated) is exhausted. Wait Retry-After seconds and
                retry. An unexpected server failure. The body still follows the JSON error contract; retry with
                exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_me(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncConnectionWithRawResponse:
        return self._with_raw_response


class ConnectionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_me(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1MeResponse, GetMeErrorBody]:
        """Auth test / connection label. Returns the organization the key is scoped to. Use this to verify a key before
        configuring an integration.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/me"),
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[ApiV1MeResponse],
            error_mapper=get_me_error_mapper,
            request_options=request_options,
        )


class AsyncConnectionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_me(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1MeResponse, GetMeErrorBody]:
        """Auth test / connection label. Returns the organization the key is scoped to. Use this to verify a key before
        configuring an integration.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/me"),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[ApiV1MeResponse],
            error_mapper=get_me_error_mapper,
            request_options=request_options,
        )
