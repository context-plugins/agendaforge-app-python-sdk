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
from ..errors.get_job_error import GetJobErrorBody, get_job_error_mapper
from ..errors.import_contacts_error import ImportContactsErrorBody, import_contacts_error_mapper
from ..errors.import_tickets_error import ImportTicketsErrorBody, import_tickets_error_mapper
from ..models.import_contacts_request import ImportContactsRequest, ImportContactsRequestDict
from ..models.import_job_accepted import ImportJobAccepted
from ..models.import_tickets_request import ImportTicketsRequest, ImportTicketsRequestDict
from ..models.tickets_import_job import TicketsImportJob
from ..models.unions.api_v1_jobs_response import ApiV1JobsResponse
from ..server.server import Server


class Jobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobsWithRawResponse(client, server, auth)

    def get_job(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiV1JobsResponse:
        """Returns the current status and result counters of a job created by POST /api/v1/imports/contacts or POST
        /api/v1/imports/tickets. A contacts_import job needs a key with public_api; a tickets_import job needs a key
        with tickets:import. Jobs are retained for 7 days; unknown, expired, and cross-organization ids all answer 404.
        Poll with backoff (a 1,000-item import typically completes within a minute).

        Args:
            id_: The jobId returned by the 202 response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The job with live progress counters. The shape depends on the job type.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_job(id_, request_options=request_options))

    def import_contacts(
        self,
        body: ImportContactsRequest | ImportContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ImportJobAccepted:
        """Async job pattern: accepts the items, returns 202 Accepted immediately with a job id and statusUrl (also sent
        as the Location header), and processes the import in the background. Poll GET /api/v1/jobs/{id} until status is
        completed or failed; the job result carries created/failed counts and up to 50 per-item errors. Items behave
        exactly like single POST /api/v1/contacts requests.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The job was accepted. Poll statusUrl (also in the Location header) for progress.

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
            self._with_raw_response.import_contacts(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def import_tickets(
        self,
        body: ImportTicketsRequest | ImportTicketsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TicketsImportJob:
        """Sends ticket rows from your own ticketing system to one event, with the same rules as a file import in the
        app. Requires the tickets:import scope (public_api alone is not enough). Each row is matched by reference: a new
        reference creates a ticket and needs a name (name, or firstName and lastName) and a ticketType; a reference that
        already exists may carry only what changed. Rows not in the request are left alone. The event must be activated
        and set up for imported tickets, and only one import runs per event at a time. Up to 100 tickets are applied
        inside the request and answer 200 with the job already completed; 101 to 1,000 tickets answer 202 Accepted with
        a statusUrl (also sent as the Location header) to poll at GET /api/v1/jobs/{id}. Rows fail independently: a row
        problem counts toward result.failed and is listed in result.errors (first 50) without stopping the other rows.
        Whole-request problems (an unreadable body, a bad field type, duplicate or too-short scanKey values, more than
        50 ticket types) answer 400 and nothing is imported. Besides the per-key limit, each event accepts 12 ticket
        import requests per minute. With an Idempotency-Key, a repeat of the same request returns the original response
        (status, body, and Location) with Idempotent-Replay: true, not current progress; poll statusUrl for that.

        Args:
            body: A JSON object of at most 2 MB.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Up to 100 tickets: the import finished inside the request. The job is completed and result carries the final
            counts.

        Raises:
            ApiError: The body is not a JSON object of at most 2 MB, eventId is missing, tickets is not an array of 1 to
                1,000 objects, a field has the wrong type, or the rows break a whole-request rule (duplicate or
                too-short scanKey values, more than 50 ticket types, more than 12 answers or an over-long value in a
                row). Nothing was imported. The API key is missing, malformed, invalid, expired, or revoked. The event
                is not activated yet. Ticket imports need an activated event. The key lacks the tickets:import scope, or
                the event does not belong to the key's organization. No such endpoint under /api/v1. The message lists
                the valid endpoints. Another import is already running for this event, the event is not set up for
                imported tickets, or the Idempotency-Key was already used for a different endpoint or a different
                request body. The fixed window for this API key (120 requests per minute) or IP (30 per minute,
                unauthenticated) is exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The
                body still follows the JSON error contract; retry with exponential backoff. ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.import_tickets(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> JobsWithRawResponse:
        return self._with_raw_response


class AsyncJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobsWithRawResponse(client, server, auth)

    async def get_job(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> ApiV1JobsResponse:
        """Returns the current status and result counters of a job created by POST /api/v1/imports/contacts or POST
        /api/v1/imports/tickets. A contacts_import job needs a key with public_api; a tickets_import job needs a key
        with tickets:import. Jobs are retained for 7 days; unknown, expired, and cross-organization ids all answer 404.
        Poll with backoff (a 1,000-item import typically completes within a minute).

        Args:
            id_: The jobId returned by the 202 response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The job with live progress counters. The shape depends on the job type.

        Raises:
            ApiError: A required field is missing or invalid, an unknown event was supplied, or a referenced record is
                not owned by the key's organization. The API key is missing, malformed, invalid, expired, or revoked.
                The API key is valid but does not include the public_api scope. Create a key with the public_api scope
                in Settings > API Tokens. No such endpoint under /api/v1. The message lists the valid endpoints. The
                fixed window for this API key (120 requests per minute) or IP (30 per minute, unauthenticated) is
                exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The body still follows the
                JSON error contract; retry with exponential backoff. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_job(id_, request_options=request_options))

    async def import_contacts(
        self,
        body: ImportContactsRequest | ImportContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ImportJobAccepted:
        """Async job pattern: accepts the items, returns 202 Accepted immediately with a job id and statusUrl (also sent
        as the Location header), and processes the import in the background. Poll GET /api/v1/jobs/{id} until status is
        completed or failed; the job result carries created/failed counts and up to 50 per-item errors. Items behave
        exactly like single POST /api/v1/contacts requests.

        Args:
            body: The request body.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The job was accepted. Poll statusUrl (also in the Location header) for progress.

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
            await self._with_raw_response.import_contacts(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def import_tickets(
        self,
        body: ImportTicketsRequest | ImportTicketsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TicketsImportJob:
        """Sends ticket rows from your own ticketing system to one event, with the same rules as a file import in the
        app. Requires the tickets:import scope (public_api alone is not enough). Each row is matched by reference: a new
        reference creates a ticket and needs a name (name, or firstName and lastName) and a ticketType; a reference that
        already exists may carry only what changed. Rows not in the request are left alone. The event must be activated
        and set up for imported tickets, and only one import runs per event at a time. Up to 100 tickets are applied
        inside the request and answer 200 with the job already completed; 101 to 1,000 tickets answer 202 Accepted with
        a statusUrl (also sent as the Location header) to poll at GET /api/v1/jobs/{id}. Rows fail independently: a row
        problem counts toward result.failed and is listed in result.errors (first 50) without stopping the other rows.
        Whole-request problems (an unreadable body, a bad field type, duplicate or too-short scanKey values, more than
        50 ticket types) answer 400 and nothing is imported. Besides the per-key limit, each event accepts 12 ticket
        import requests per minute. With an Idempotency-Key, a repeat of the same request returns the original response
        (status, body, and Location) with Idempotent-Replay: true, not current progress; poll statusUrl for that.

        Args:
            body: A JSON object of at most 2 MB.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Up to 100 tickets: the import finished inside the request. The job is completed and result carries the final
            counts.

        Raises:
            ApiError: The body is not a JSON object of at most 2 MB, eventId is missing, tickets is not an array of 1 to
                1,000 objects, a field has the wrong type, or the rows break a whole-request rule (duplicate or
                too-short scanKey values, more than 50 ticket types, more than 12 answers or an over-long value in a
                row). Nothing was imported. The API key is missing, malformed, invalid, expired, or revoked. The event
                is not activated yet. Ticket imports need an activated event. The key lacks the tickets:import scope, or
                the event does not belong to the key's organization. No such endpoint under /api/v1. The message lists
                the valid endpoints. Another import is already running for this event, the event is not set up for
                imported tickets, or the Idempotency-Key was already used for a different endpoint or a different
                request body. The fixed window for this API key (120 requests per minute) or IP (30 per minute,
                unauthenticated) is exhausted. Wait Retry-After seconds and retry. An unexpected server failure. The
                body still follows the JSON error contract; retry with exponential backoff. ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.import_tickets(
                body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncJobsWithRawResponse:
        return self._with_raw_response


class JobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_job(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1JobsResponse, GetJobErrorBody]:
        """Returns the current status and result counters of a job created by POST /api/v1/imports/contacts or POST
        /api/v1/imports/tickets. A contacts_import job needs a key with public_api; a tickets_import job needs a key
        with tickets:import. Jobs are retained for 7 days; unknown, expired, and cross-organization ids all answer 404.
        Poll with backoff (a 1,000-item import typically completes within a minute).

        Args:
            id_: The jobId returned by the 202 response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/jobs/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=AnySchemes(
                self._auth.bearer_api_key,
                self._auth.header_api_key,
                self._auth.bearer_api_key,
                self._auth.header_api_key,
            ),
            decoder=json_decoder[ApiV1JobsResponse],
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    def import_contacts(
        self,
        body: ImportContactsRequest | ImportContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportJobAccepted, ImportContactsErrorBody]:
        """Async job pattern: accepts the items, returns 202 Accepted immediately with a job id and statusUrl (also sent
        as the Location header), and processes the import in the background. Poll GET /api/v1/jobs/{id} until status is
        completed or failed; the job result carries created/failed counts and up to 50 per-item errors. Items behave
        exactly like single POST /api/v1/contacts requests.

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
            url_template=self._server.default("/api/v1/imports/contacts"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[ImportContactsRequest | ImportContactsRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[ImportJobAccepted],
            error_mapper=import_contacts_error_mapper,
            request_options=request_options,
        )

    def import_tickets(
        self,
        body: ImportTicketsRequest | ImportTicketsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TicketsImportJob, ImportTicketsErrorBody]:
        """Sends ticket rows from your own ticketing system to one event, with the same rules as a file import in the
        app. Requires the tickets:import scope (public_api alone is not enough). Each row is matched by reference: a new
        reference creates a ticket and needs a name (name, or firstName and lastName) and a ticketType; a reference that
        already exists may carry only what changed. Rows not in the request are left alone. The event must be activated
        and set up for imported tickets, and only one import runs per event at a time. Up to 100 tickets are applied
        inside the request and answer 200 with the job already completed; 101 to 1,000 tickets answer 202 Accepted with
        a statusUrl (also sent as the Location header) to poll at GET /api/v1/jobs/{id}. Rows fail independently: a row
        problem counts toward result.failed and is listed in result.errors (first 50) without stopping the other rows.
        Whole-request problems (an unreadable body, a bad field type, duplicate or too-short scanKey values, more than
        50 ticket types) answer 400 and nothing is imported. Besides the per-key limit, each event accepts 12 ticket
        import requests per minute. With an Idempotency-Key, a repeat of the same request returns the original response
        (status, body, and Location) with Idempotent-Replay: true, not current progress; poll statusUrl for that.

        Args:
            body: A JSON object of at most 2 MB.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/imports/tickets"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[ImportTicketsRequest | ImportTicketsRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=json_decoder[TicketsImportJob],
            error_mapper=import_tickets_error_mapper,
            request_options=request_options,
        )


class AsyncJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_job(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1JobsResponse, GetJobErrorBody]:
        """Returns the current status and result counters of a job created by POST /api/v1/imports/contacts or POST
        /api/v1/imports/tickets. A contacts_import job needs a key with public_api; a tickets_import job needs a key
        with tickets:import. Jobs are retained for 7 days; unknown, expired, and cross-organization ids all answer 404.
        Poll with backoff (a 1,000-item import typically completes within a minute).

        Args:
            id_: The jobId returned by the 202 response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/jobs/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=AsyncAnySchemes(
                self._auth.bearer_api_key,
                self._auth.header_api_key,
                self._auth.bearer_api_key,
                self._auth.header_api_key,
            ),
            decoder=async_json_decoder[ApiV1JobsResponse],
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    async def import_contacts(
        self,
        body: ImportContactsRequest | ImportContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportJobAccepted, ImportContactsErrorBody]:
        """Async job pattern: accepts the items, returns 202 Accepted immediately with a job id and statusUrl (also sent
        as the Location header), and processes the import in the background. Poll GET /api/v1/jobs/{id} until status is
        completed or failed; the job result carries created/failed counts and up to 50 per-item errors. Items behave
        exactly like single POST /api/v1/contacts requests.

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
            url_template=self._server.default("/api/v1/imports/contacts"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[ImportContactsRequest | ImportContactsRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[ImportJobAccepted],
            error_mapper=import_contacts_error_mapper,
            request_options=request_options,
        )

    async def import_tickets(
        self,
        body: ImportTicketsRequest | ImportTicketsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TicketsImportJob, ImportTicketsErrorBody]:
        """Sends ticket rows from your own ticketing system to one event, with the same rules as a file import in the
        app. Requires the tickets:import scope (public_api alone is not enough). Each row is matched by reference: a new
        reference creates a ticket and needs a name (name, or firstName and lastName) and a ticketType; a reference that
        already exists may carry only what changed. Rows not in the request are left alone. The event must be activated
        and set up for imported tickets, and only one import runs per event at a time. Up to 100 tickets are applied
        inside the request and answer 200 with the job already completed; 101 to 1,000 tickets answer 202 Accepted with
        a statusUrl (also sent as the Location header) to poll at GET /api/v1/jobs/{id}. Rows fail independently: a row
        problem counts toward result.failed and is listed in result.errors (first 50) without stopping the other rows.
        Whole-request problems (an unreadable body, a bad field type, duplicate or too-short scanKey values, more than
        50 ticket types) answer 400 and nothing is imported. Besides the per-key limit, each event accepts 12 ticket
        import requests per minute. With an Idempotency-Key, a repeat of the same request returns the original response
        (status, body, and Location) with Idempotent-Replay: true, not current progress; poll statusUrl for that.

        Args:
            body: A JSON object of at most 2 MB.
            idempotency_key: Optional key for safe retries, retained for 24 hours. Repeating the same request on the
                same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a
                different endpoint returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/imports/tickets"),
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[ImportTicketsRequest | ImportTicketsRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_api_key, self._auth.header_api_key),
            decoder=async_json_decoder[TicketsImportJob],
            error_mapper=import_tickets_error_mapper,
            request_options=request_options,
        )
