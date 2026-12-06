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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_contact_error import CreateContactErrorBody, create_contact_error_mapper
from ..errors.create_contacts_batch_error import CreateContactsBatchErrorBody, create_contacts_batch_error_mapper
from ..errors.create_session_error import CreateSessionErrorBody, create_session_error_mapper
from ..errors.create_sponsor_error import CreateSponsorErrorBody, create_sponsor_error_mapper
from ..errors.list_contacts_error import ListContactsErrorBody, list_contacts_error_mapper
from ..errors.list_sessions_error import ListSessionsErrorBody, list_sessions_error_mapper
from ..errors.list_sponsors_error import ListSponsorsErrorBody, list_sponsors_error_mapper
from ..models.api_v1_contacts_response import ApiV1ContactsResponse
from ..models.api_v1_sessions_response import ApiV1SessionsResponse
from ..models.api_v1_sponsors_response import ApiV1SponsorsResponse
from ..models.batch_contacts_request import BatchContactsRequest, BatchContactsRequestDict
from ..models.batch_contacts_response import BatchContactsResponse
from ..models.contact import Contact
from ..models.create_contact_request import CreateContactRequest, CreateContactRequestDict
from ..models.create_session_request import CreateSessionRequest, CreateSessionRequestDict
from ..models.create_sponsor_request import CreateSponsorRequest, CreateSponsorRequestDict
from ..models.session import Session
from ..models.sponsor import Sponsor
from ..server.server import Server


class Records:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecordsWithRawResponse(client, server, auth)

    def create_contact(
        self,
        body: CreateContactRequest | CreateContactRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Contact:
        """Creates a contact in the key's organization and fires the contact.added trigger. Duplicate emails are
        rejected with 400 VALIDATION_ERROR.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The created contact.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                Idempotency-Key was already used on a different endpoint within the 24 hour retention window. The fixed
                window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is exhausted.
                Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the JSON error
                contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.create_contact(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def create_contacts_batch(
        self,
        body: BatchContactsRequest | BatchContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchContactsResponse:
        """Synchronous batch create. Each item behaves exactly like a single POST /api/v1/contacts request (same
        validation, same contact.added trigger). Items succeed or fail independently: the response pairs every input
        index with either the created contact or a typed error, so one duplicate email never fails the whole batch. For
        larger sets use POST /api/v1/imports/contacts.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Per-item results in input order plus a summary. HTTP 200 even when some items fail; inspect
            results[].status.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                Idempotency-Key was already used on a different endpoint within the 24 hour retention window. The fixed
                window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is exhausted.
                Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the JSON error
                contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.create_contacts_batch(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def create_session(
        self,
        body: CreateSessionRequest | CreateSessionRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Session:
        """Creates a session on an event owned by the key's organization and fires the session.added trigger. A session
        must be accepted before it can be scheduled. Supply an accepted-category statusId from this event when assigning
        a time.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The created session.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                Idempotency-Key was already used on a different endpoint within the 24 hour retention window. The fixed
                window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is exhausted.
                Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the JSON error
                contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.create_session(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def create_sponsor(
        self,
        body: CreateSponsorRequest | CreateSponsorRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Sponsor:
        """Creates a sponsor on an event owned by the key's organization and fires the sponsor.added trigger.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The created sponsor.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                Idempotency-Key was already used on a different endpoint within the 24 hour retention window. The fixed
                window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is exhausted.
                Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the JSON error
                contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.create_sponsor(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def list_contacts(
        self, *, limit: int | None = 25, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV1ContactsResponse:
        """Lists the organization's contacts, newest first. Page with ?limit= (1-100, default 25) and ?cursor= (the
        previous response's nextCursor). The cursor is opaque; never construct one. Objects match the Contact shape
        emitted by webhooks and POST /api/v1/contacts.

        Args:
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of contacts, newest first.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_contacts(limit=limit, cursor=cursor, request_options=request_options)
        )

    def list_sessions(
        self,
        event_id: str,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1SessionsResponse:
        """Lists sessions on one event owned by the key's organization, newest first. eventId is required; page with
        ?limit= (1-100, default 25) and ?cursor=. Objects match the Session shape emitted by webhooks and POST
        /api/v1/sessions.

        Args:
            event_id: The event to list within; must be owned by the key's organization (anything else answers 403
                FORBIDDEN).
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of sessions, newest first.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_sessions(event_id, limit=limit, cursor=cursor, request_options=request_options)
        )

    def list_sponsors(
        self,
        event_id: str,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1SponsorsResponse:
        """Lists sponsors on one event owned by the key's organization, newest first. eventId is required; page with
        ?limit= (1-100, default 25) and ?cursor=. Objects match the Sponsor shape emitted by webhooks and POST
        /api/v1/sponsors.

        Args:
            event_id: The event to list within; must be owned by the key's organization (anything else answers 403
                FORBIDDEN).
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of sponsors, newest first.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_sponsors(event_id, limit=limit, cursor=cursor, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RecordsWithRawResponse:
        return self._with_raw_response


class AsyncRecords:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecordsWithRawResponse(client, server, auth)

    async def create_contact(
        self,
        body: CreateContactRequest | CreateContactRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Contact:
        """Creates a contact in the key's organization and fires the contact.added trigger. Duplicate emails are
        rejected with 400 VALIDATION_ERROR.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The created contact.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                Idempotency-Key was already used on a different endpoint within the 24 hour retention window. The fixed
                window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is exhausted.
                Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the JSON error
                contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.create_contact(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def create_contacts_batch(
        self,
        body: BatchContactsRequest | BatchContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchContactsResponse:
        """Synchronous batch create. Each item behaves exactly like a single POST /api/v1/contacts request (same
        validation, same contact.added trigger). Items succeed or fail independently: the response pairs every input
        index with either the created contact or a typed error, so one duplicate email never fails the whole batch. For
        larger sets use POST /api/v1/imports/contacts.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Per-item results in input order plus a summary. HTTP 200 even when some items fail; inspect
            results[].status.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                Idempotency-Key was already used on a different endpoint within the 24 hour retention window. The fixed
                window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is exhausted.
                Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the JSON error
                contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.create_contacts_batch(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def create_session(
        self,
        body: CreateSessionRequest | CreateSessionRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Session:
        """Creates a session on an event owned by the key's organization and fires the session.added trigger. A session
        must be accepted before it can be scheduled. Supply an accepted-category statusId from this event when assigning
        a time.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The created session.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                Idempotency-Key was already used on a different endpoint within the 24 hour retention window. The fixed
                window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is exhausted.
                Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the JSON error
                contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.create_session(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def create_sponsor(
        self,
        body: CreateSponsorRequest | CreateSponsorRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Sponsor:
        """Creates a sponsor on an event owned by the key's organization and fires the sponsor.added trigger.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The created sponsor.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                Idempotency-Key was already used on a different endpoint within the 24 hour retention window. The fixed
                window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is exhausted.
                Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the JSON error
                contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.create_sponsor(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def list_contacts(
        self,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1ContactsResponse:
        """Lists the organization's contacts, newest first. Page with ?limit= (1-100, default 25) and ?cursor= (the
        previous response's nextCursor). The cursor is opaque; never construct one. Objects match the Contact shape
        emitted by webhooks and POST /api/v1/contacts.

        Args:
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of contacts, newest first.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_contacts(limit=limit, cursor=cursor, request_options=request_options)
        )

    async def list_sessions(
        self,
        event_id: str,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1SessionsResponse:
        """Lists sessions on one event owned by the key's organization, newest first. eventId is required; page with
        ?limit= (1-100, default 25) and ?cursor=. Objects match the Session shape emitted by webhooks and POST
        /api/v1/sessions.

        Args:
            event_id: The event to list within; must be owned by the key's organization (anything else answers 403
                FORBIDDEN).
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of sessions, newest first.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_sessions(
                event_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def list_sponsors(
        self,
        event_id: str,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1SponsorsResponse:
        """Lists sponsors on one event owned by the key's organization, newest first. eventId is required; page with
        ?limit= (1-100, default 25) and ?cursor=. Objects match the Sponsor shape emitted by webhooks and POST
        /api/v1/sponsors.

        Args:
            event_id: The event to list within; must be owned by the key's organization (anything else answers 403
                FORBIDDEN).
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of sponsors, newest first.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_sponsors(
                event_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecordsWithRawResponse:
        return self._with_raw_response


class RecordsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_contact(
        self,
        body: CreateContactRequest | CreateContactRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Contact, CreateContactErrorBody]:
        """Creates a contact in the key's organization and fires the contact.added trigger. Duplicate emails are
        rejected with 400 VALIDATION_ERROR.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/contacts"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateContactRequest | CreateContactRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[Contact],
            error_mapper=create_contact_error_mapper,
            request_options=request_options,
        )

    def create_contacts_batch(
        self,
        body: BatchContactsRequest | BatchContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchContactsResponse, CreateContactsBatchErrorBody]:
        """Synchronous batch create. Each item behaves exactly like a single POST /api/v1/contacts request (same
        validation, same contact.added trigger). Items succeed or fail independently: the response pairs every input
        index with either the created contact or a typed error, so one duplicate email never fails the whole batch. For
        larger sets use POST /api/v1/imports/contacts.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/contacts/batch"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[BatchContactsRequest | BatchContactsRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[BatchContactsResponse],
            error_mapper=create_contacts_batch_error_mapper,
            request_options=request_options,
        )

    def create_session(
        self,
        body: CreateSessionRequest | CreateSessionRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Session, CreateSessionErrorBody]:
        """Creates a session on an event owned by the key's organization and fires the session.added trigger. A session
        must be accepted before it can be scheduled. Supply an accepted-category statusId from this event when assigning
        a time.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/sessions"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateSessionRequest | CreateSessionRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[Session],
            error_mapper=create_session_error_mapper,
            request_options=request_options,
        )

    def create_sponsor(
        self,
        body: CreateSponsorRequest | CreateSponsorRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Sponsor, CreateSponsorErrorBody]:
        """Creates a sponsor on an event owned by the key's organization and fires the sponsor.added trigger.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/sponsors"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateSponsorRequest | CreateSponsorRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[Sponsor],
            error_mapper=create_sponsor_error_mapper,
            request_options=request_options,
        )

    def list_contacts(
        self, *, limit: int | None = 25, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1ContactsResponse, ListContactsErrorBody]:
        """Lists the organization's contacts, newest first. Page with ?limit= (1-100, default 25) and ?cursor= (the
        previous response's nextCursor). The cursor is opaque; never construct one. Objects match the Contact shape
        emitted by webhooks and POST /api/v1/contacts.

        Args:
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/contacts"),
            query_params=[param[int | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[ApiV1ContactsResponse],
            error_mapper=list_contacts_error_mapper,
            request_options=request_options,
        )

    def list_sessions(
        self,
        event_id: str,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1SessionsResponse, ListSessionsErrorBody]:
        """Lists sessions on one event owned by the key's organization, newest first. eventId is required; page with
        ?limit= (1-100, default 25) and ?cursor=. Objects match the Session shape emitted by webhooks and POST
        /api/v1/sessions.

        Args:
            event_id: The event to list within; must be owned by the key's organization (anything else answers 403
                FORBIDDEN).
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sessions"),
            query_params=[
                param[str]("eventId", event_id),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[ApiV1SessionsResponse],
            error_mapper=list_sessions_error_mapper,
            request_options=request_options,
        )

    def list_sponsors(
        self,
        event_id: str,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1SponsorsResponse, ListSponsorsErrorBody]:
        """Lists sponsors on one event owned by the key's organization, newest first. eventId is required; page with
        ?limit= (1-100, default 25) and ?cursor=. Objects match the Sponsor shape emitted by webhooks and POST
        /api/v1/sponsors.

        Args:
            event_id: The event to list within; must be owned by the key's organization (anything else answers 403
                FORBIDDEN).
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sponsors"),
            query_params=[
                param[str]("eventId", event_id),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[ApiV1SponsorsResponse],
            error_mapper=list_sponsors_error_mapper,
            request_options=request_options,
        )


class AsyncRecordsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_contact(
        self,
        body: CreateContactRequest | CreateContactRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Contact, CreateContactErrorBody]:
        """Creates a contact in the key's organization and fires the contact.added trigger. Duplicate emails are
        rejected with 400 VALIDATION_ERROR.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/contacts"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateContactRequest | CreateContactRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[Contact],
            error_mapper=create_contact_error_mapper,
            request_options=request_options,
        )

    async def create_contacts_batch(
        self,
        body: BatchContactsRequest | BatchContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchContactsResponse, CreateContactsBatchErrorBody]:
        """Synchronous batch create. Each item behaves exactly like a single POST /api/v1/contacts request (same
        validation, same contact.added trigger). Items succeed or fail independently: the response pairs every input
        index with either the created contact or a typed error, so one duplicate email never fails the whole batch. For
        larger sets use POST /api/v1/imports/contacts.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/contacts/batch"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[BatchContactsRequest | BatchContactsRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[BatchContactsResponse],
            error_mapper=create_contacts_batch_error_mapper,
            request_options=request_options,
        )

    async def create_session(
        self,
        body: CreateSessionRequest | CreateSessionRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Session, CreateSessionErrorBody]:
        """Creates a session on an event owned by the key's organization and fires the session.added trigger. A session
        must be accepted before it can be scheduled. Supply an accepted-category statusId from this event when assigning
        a time.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/sessions"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateSessionRequest | CreateSessionRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[Session],
            error_mapper=create_session_error_mapper,
            request_options=request_options,
        )

    async def create_sponsor(
        self,
        body: CreateSponsorRequest | CreateSponsorRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Sponsor, CreateSponsorErrorBody]:
        """Creates a sponsor on an event owned by the key's organization and fires the sponsor.added trigger.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/sponsors"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateSponsorRequest | CreateSponsorRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[Sponsor],
            error_mapper=create_sponsor_error_mapper,
            request_options=request_options,
        )

    async def list_contacts(
        self,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ContactsResponse, ListContactsErrorBody]:
        """Lists the organization's contacts, newest first. Page with ?limit= (1-100, default 25) and ?cursor= (the
        previous response's nextCursor). The cursor is opaque; never construct one. Objects match the Contact shape
        emitted by webhooks and POST /api/v1/contacts.

        Args:
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/contacts"),
            query_params=[param[int | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[ApiV1ContactsResponse],
            error_mapper=list_contacts_error_mapper,
            request_options=request_options,
        )

    async def list_sessions(
        self,
        event_id: str,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1SessionsResponse, ListSessionsErrorBody]:
        """Lists sessions on one event owned by the key's organization, newest first. eventId is required; page with
        ?limit= (1-100, default 25) and ?cursor=. Objects match the Session shape emitted by webhooks and POST
        /api/v1/sessions.

        Args:
            event_id: The event to list within; must be owned by the key's organization (anything else answers 403
                FORBIDDEN).
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sessions"),
            query_params=[
                param[str]("eventId", event_id),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[ApiV1SessionsResponse],
            error_mapper=list_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_sponsors(
        self,
        event_id: str,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1SponsorsResponse, ListSponsorsErrorBody]:
        """Lists sponsors on one event owned by the key's organization, newest first. eventId is required; page with
        ?limit= (1-100, default 25) and ?cursor=. Objects match the Sponsor shape emitted by webhooks and POST
        /api/v1/sponsors.

        Args:
            event_id: The event to list within; must be owned by the key's organization (anything else answers 403
                FORBIDDEN).
            limit: Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.
            cursor: Opaque continuation token from the previous response's nextCursor. Omit for the first page. A
                malformed cursor answers 400 VALIDATION_ERROR.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sponsors"),
            query_params=[
                param[str]("eventId", event_id),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[ApiV1SponsorsResponse],
            error_mapper=list_sponsors_error_mapper,
            request_options=request_options,
        )
