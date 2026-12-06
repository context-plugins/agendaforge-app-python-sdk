from __future__ import annotations

from uuid import UUID, uuid4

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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_trigger_sample_error import GetTriggerSampleErrorBody, get_trigger_sample_error_mapper
from ..errors.subscribe_hook_error import SubscribeHookErrorBody, subscribe_hook_error_mapper
from ..errors.unsubscribe_hook_error import UnsubscribeHookErrorBody, unsubscribe_hook_error_mapper
from ..models.api_v1_hooks_request import ApiV1HooksRequest, ApiV1HooksRequestDict
from ..models.api_v1_hooks_response import ApiV1HooksResponse
from ..models.api_v1_hooks_response_unsubscribe_hook import ApiV1HooksResponseUnsubscribeHook
from ..models.enums.source import SourceOrStr
from ..models.enums.webhook_event import WebhookEventOrStr
from ..models.unions.api_v1_triggers_sample_response import ApiV1TriggersSampleResponse
from ..server.server import Server


class WebhooksApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WebhooksApiWithRawResponse(client, server, auth)

    def get_trigger_sample(
        self, event: WebhookEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ApiV1TriggersSampleResponse]:
        """Returns recent records for field mapping in integration builders. Each object matches the payload field of a
        live webhook delivery exactly; the delivery additionally wraps it in an { event, timestamp, payload } envelope.
        May be an empty array for a new organization.

        Args:
            event: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Recent records shaped like the corresponding delivery payload (Contact, Session, or Sponsor for their
            events; submission, review, speaker, and event payloads for the rest).

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_trigger_sample(event, request_options=request_options))

    def subscribe_hook(
        self,
        body: ApiV1HooksRequest | ApiV1HooksRequestDict,
        *,
        source: SourceOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1HooksResponse:
        """Re-subscribing the same URL and event is a no-op that returns the existing subscription id. Each delivery
        POSTs an envelope of the form { event, timestamp, payload }, where payload is the resource object; map payload.*
        rather than the top level. Deliveries are retried up to 3 times and carry an X-Webhook-Signature header
        (HMAC-SHA256 of the raw request body, keyed with the endpoint signing secret). This endpoint does not return
        that secret, so a subscription made here cannot be verified; use a long, unguessable target URL over HTTPS.
        Webhooks added in the AgendaForge app show their secret once, at creation.

        Args:
            body: The request body.
            source: Tags the platform the subscription belongs to. Anything other than "make" or "n8n" (including
                omitting the parameter) records "zapier".
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The subscription id (existing id when re-subscribing).

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.subscribe_hook(body, source=source, request_options=request_options))

    def unsubscribe_hook(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV1HooksResponseUnsubscribeHook:
        """Idempotent: deleting an unknown or already-deleted id returns success.

        Args:
            id_: The subscription id returned by POST /api/v1/hooks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The subscription is gone.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.unsubscribe_hook(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> WebhooksApiWithRawResponse:
        return self._with_raw_response


class AsyncWebhooksApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWebhooksApiWithRawResponse(client, server, auth)

    async def get_trigger_sample(
        self, event: WebhookEventOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ApiV1TriggersSampleResponse]:
        """Returns recent records for field mapping in integration builders. Each object matches the payload field of a
        live webhook delivery exactly; the delivery additionally wraps it in an { event, timestamp, payload } envelope.
        May be an empty array for a new organization.

        Args:
            event: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Recent records shaped like the corresponding delivery payload (Contact, Session, or Sponsor for their
            events; submission, review, speaker, and event payloads for the rest).

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_trigger_sample(event, request_options=request_options))

    async def subscribe_hook(
        self,
        body: ApiV1HooksRequest | ApiV1HooksRequestDict,
        *,
        source: SourceOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1HooksResponse:
        """Re-subscribing the same URL and event is a no-op that returns the existing subscription id. Each delivery
        POSTs an envelope of the form { event, timestamp, payload }, where payload is the resource object; map payload.*
        rather than the top level. Deliveries are retried up to 3 times and carry an X-Webhook-Signature header
        (HMAC-SHA256 of the raw request body, keyed with the endpoint signing secret). This endpoint does not return
        that secret, so a subscription made here cannot be verified; use a long, unguessable target URL over HTTPS.
        Webhooks added in the AgendaForge app show their secret once, at creation.

        Args:
            body: The request body.
            source: Tags the platform the subscription belongs to. Anything other than "make" or "n8n" (including
                omitting the parameter) records "zapier".
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The subscription id (existing id when re-subscribing).

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.subscribe_hook(body, source=source, request_options=request_options)
        )

    async def unsubscribe_hook(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiV1HooksResponseUnsubscribeHook:
        """Idempotent: deleting an unknown or already-deleted id returns success.

        Args:
            id_: The subscription id returned by POST /api/v1/hooks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The subscription is gone.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.unsubscribe_hook(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWebhooksApiWithRawResponse:
        return self._with_raw_response


class WebhooksApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_trigger_sample(
        self, event: WebhookEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ApiV1TriggersSampleResponse], GetTriggerSampleErrorBody]:
        """Returns recent records for field mapping in integration builders. Each object matches the payload field of a
        live webhook delivery exactly; the delivery additionally wraps it in an { event, timestamp, payload } envelope.
        May be an empty array for a new organization.

        Args:
            event: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/triggers/{event}/sample"),
            path_params=[param[WebhookEventOrStr]("event", event)],
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[list[ApiV1TriggersSampleResponse]],
            error_mapper=get_trigger_sample_error_mapper,
            request_options=request_options,
        )

    def subscribe_hook(
        self,
        body: ApiV1HooksRequest | ApiV1HooksRequestDict,
        *,
        source: SourceOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1HooksResponse, SubscribeHookErrorBody]:
        """Re-subscribing the same URL and event is a no-op that returns the existing subscription id. Each delivery
        POSTs an envelope of the form { event, timestamp, payload }, where payload is the resource object; map payload.*
        rather than the top level. Deliveries are retried up to 3 times and carry an X-Webhook-Signature header
        (HMAC-SHA256 of the raw request body, keyed with the endpoint signing secret). This endpoint does not return
        that secret, so a subscription made here cannot be verified; use a long, unguessable target URL over HTTPS.
        Webhooks added in the AgendaForge app show their secret once, at creation.

        Args:
            body: The request body.
            source: Tags the platform the subscription belongs to. Anything other than "make" or "n8n" (including
                omitting the parameter) records "zapier".
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/hooks"),
            query_params=[param[SourceOrStr | None]("source", source)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1HooksRequest | ApiV1HooksRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[ApiV1HooksResponse],
            error_mapper=subscribe_hook_error_mapper,
            request_options=request_options,
        )

    def unsubscribe_hook(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1HooksResponseUnsubscribeHook, UnsubscribeHookErrorBody]:
        """Idempotent: deleting an unknown or already-deleted id returns success.

        Args:
            id_: The subscription id returned by POST /api/v1/hooks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/hooks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[ApiV1HooksResponseUnsubscribeHook],
            error_mapper=unsubscribe_hook_error_mapper,
            request_options=request_options,
        )


class AsyncWebhooksApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_trigger_sample(
        self, event: WebhookEventOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ApiV1TriggersSampleResponse], GetTriggerSampleErrorBody]:
        """Returns recent records for field mapping in integration builders. Each object matches the payload field of a
        live webhook delivery exactly; the delivery additionally wraps it in an { event, timestamp, payload } envelope.
        May be an empty array for a new organization.

        Args:
            event: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/triggers/{event}/sample"),
            path_params=[param[WebhookEventOrStr]("event", event)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[list[ApiV1TriggersSampleResponse]],
            error_mapper=get_trigger_sample_error_mapper,
            request_options=request_options,
        )

    async def subscribe_hook(
        self,
        body: ApiV1HooksRequest | ApiV1HooksRequestDict,
        *,
        source: SourceOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1HooksResponse, SubscribeHookErrorBody]:
        """Re-subscribing the same URL and event is a no-op that returns the existing subscription id. Each delivery
        POSTs an envelope of the form { event, timestamp, payload }, where payload is the resource object; map payload.*
        rather than the top level. Deliveries are retried up to 3 times and carry an X-Webhook-Signature header
        (HMAC-SHA256 of the raw request body, keyed with the endpoint signing secret). This endpoint does not return
        that secret, so a subscription made here cannot be verified; use a long, unguessable target URL over HTTPS.
        Webhooks added in the AgendaForge app show their secret once, at creation.

        Args:
            body: The request body.
            source: Tags the platform the subscription belongs to. Anything other than "make" or "n8n" (including
                omitting the parameter) records "zapier".
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/hooks"),
            query_params=[param[SourceOrStr | None]("source", source)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1HooksRequest | ApiV1HooksRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[ApiV1HooksResponse],
            error_mapper=subscribe_hook_error_mapper,
            request_options=request_options,
        )

    async def unsubscribe_hook(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1HooksResponseUnsubscribeHook, UnsubscribeHookErrorBody]:
        """Idempotent: deleting an unknown or already-deleted id returns success.

        Args:
            id_: The subscription id returned by POST /api/v1/hooks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/hooks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[ApiV1HooksResponseUnsubscribeHook],
            error_mapper=unsubscribe_hook_error_mapper,
            request_options=request_options,
        )
