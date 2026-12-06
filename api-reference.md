# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AgendaforgeAppClient](agendaforge_app/client.py)

## Connection

> Source: [Connection](agendaforge_app/apis/connection.py)

<details>
<summary><code>def get_me(*, request_options: RequestOptionsOrDict | None = None) -> ApiV1MeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Auth test / connection label. Returns the organization the key is scoped to. Use this to verify a key before configuring an integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connection.get_me()
    # TODO: Handle 'response' of type ApiV1MeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMeErrorBody
```

**Async**

```python
try:
    response = await async_client.connection.get_me()
    # TODO: Handle 'response' of type ApiV1MeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV1MeResponse](agendaforge_app/models/api_v1_me_response.py)</code> -- The organization the key is scoped to.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[GetMeErrorBody](agendaforge_app/errors/get_me_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Jobs

> Source: [Jobs](agendaforge_app/apis/jobs.py)

<details>
<summary><code>def get_job(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiV1JobsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current status and result counters of a job created by POST /api/v1/imports/contacts or POST /api/v1/imports/tickets. A contacts_import job needs a key with public_api; a tickets_import job needs a key with tickets:import. Jobs are retained for 7 days; unknown, expired, and cross-organization ids all answer 404. Poll with backoff (a 1,000-item import typically completes within a minute).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.get_job("some example string")
    # TODO: Handle 'response' of type ApiV1JobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.get_job("some example string")
    # TODO: Handle 'response' of type ApiV1JobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The jobId returned by the 202 response. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV1JobsResponse](agendaforge_app/models/unions/api_v1_jobs_response.py)</code> -- The job with live progress counters. The shape depends on the job type.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[GetJobErrorBody](agendaforge_app/errors/get_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_contacts(body: ImportContactsRequest | ImportContactsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ImportJobAccepted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Async job pattern: accepts the items, returns 202 Accepted immediately with a job id and statusUrl (also sent as the Location header), and processes the import in the background. Poll GET /api/v1/jobs/{id} until status is completed or failed; the job result carries created/failed counts and up to 50 per-item errors. Items behave exactly like single POST /api/v1/contacts requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.import_contacts(
        ImportContactsRequest(
            contacts=[
                CreateContactRequest(
                    first_name="some example string", last_name="some example string", email="user@example.com"
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type ImportJobAccepted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.import_contacts(
        ImportContactsRequest(
            contacts=[
                CreateContactRequest(
                    first_name="some example string", last_name="some example string", email="user@example.com"
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type ImportJobAccepted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ImportContactsRequest](agendaforge_app/models/import_contacts_request.py) \| [ImportContactsRequestDict](agendaforge_app/models/import_contacts_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional key for safe retries, retained for 24 hours. Repeating the same request on the same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a different endpoint returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ImportJobAccepted](agendaforge_app/models/import_job_accepted.py)</code> -- The job was accepted. Poll statusUrl (also in the Location header) for progress.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[ImportContactsErrorBody](agendaforge_app/errors/import_contacts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_tickets(body: ImportTicketsRequest | ImportTicketsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> TicketsImportJob</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends ticket rows from your own ticketing system to one event, with the same rules as a file import in the app. Requires the tickets:import scope (public_api alone is not enough). Each row is matched by reference: a new reference creates a ticket and needs a name (name, or firstName and lastName) and a ticketType; a reference that already exists may carry only what changed. Rows not in the request are left alone. The event must be activated and set up for imported tickets, and only one import runs per event at a time. Up to 100 tickets are applied inside the request and answer 200 with the job already completed; 101 to 1,000 tickets answer 202 Accepted with a statusUrl (also sent as the Location header) to poll at GET /api/v1/jobs/{id}. Rows fail independently: a row problem counts toward result.failed and is listed in result.errors (first 50) without stopping the other rows. Whole-request problems (an unreadable body, a bad field type, duplicate or too-short scanKey values, more than 50 ticket types) answer 400 and nothing is imported. Besides the per-key limit, each event accepts 12 ticket import requests per minute. With an Idempotency-Key, a repeat of the same request returns the original response (status, body, and Location) with Idempotent-Replay: true, not current progress; poll statusUrl for that.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.import_tickets(
        ImportTicketsRequest(
            event_id="k17e8m2q5n9p3r6s1t4v",
            tickets=[
                TicketImportRow(
                    reference="b7c1e0aa-0000-4000-8000-00000000a001",
                    name="Ana Okafor",
                    email="ana@forgelabs.example",
                    company="Forge Labs",
                    title="Head of Platform",
                    ticket_type="General",
                    status="valid",
                    scan_key="5d2f9c10-0000-4000-8000-00000000b001",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type TicketsImportJob
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportTicketsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.import_tickets(
        ImportTicketsRequest(
            event_id="k17e8m2q5n9p3r6s1t4v",
            tickets=[
                TicketImportRow(
                    reference="b7c1e0aa-0000-4000-8000-00000000a001",
                    name="Ana Okafor",
                    email="ana@forgelabs.example",
                    company="Forge Labs",
                    title="Head of Platform",
                    ticket_type="General",
                    status="valid",
                    scan_key="5d2f9c10-0000-4000-8000-00000000b001",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type TicketsImportJob
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportTicketsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ImportTicketsRequest](agendaforge_app/models/import_tickets_request.py) \| [ImportTicketsRequestDict](agendaforge_app/models/import_tickets_request.py)</code> | A JSON object of at most 2 MB. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional key for safe retries, retained for 24 hours. Repeating the same request on the same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a different endpoint returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TicketsImportJob](agendaforge_app/models/tickets_import_job.py)</code> -- Up to 100 tickets: the import finished inside the request. The job is completed and result carries the final counts.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[ImportTicketsErrorBody](agendaforge_app/errors/import_tickets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Records

> Source: [Records](agendaforge_app/apis/records.py)

<details>
<summary><code>def create_contact(body: CreateContactRequest | CreateContactRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Contact</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a contact in the key's organization and fires the contact.added trigger. Duplicate emails are rejected with 400 VALIDATION_ERROR.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.records.create_contact(
        CreateContactRequest(
            first_name="some example string", last_name="some example string", email="user@example.com"
        ),
    )
    # TODO: Handle 'response' of type Contact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactErrorBody
```

**Async**

```python
try:
    response = await async_client.records.create_contact(
        CreateContactRequest(
            first_name="some example string", last_name="some example string", email="user@example.com"
        ),
    )
    # TODO: Handle 'response' of type Contact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateContactRequest](agendaforge_app/models/create_contact_request.py) \| [CreateContactRequestDict](agendaforge_app/models/create_contact_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional key for safe retries, retained for 24 hours. Repeating the same request on the same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a different endpoint returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Contact](agendaforge_app/models/contact.py)</code> -- The created contact.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[CreateContactErrorBody](agendaforge_app/errors/create_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_contacts_batch(body: BatchContactsRequest | BatchContactsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchContactsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Synchronous batch create. Each item behaves exactly like a single POST /api/v1/contacts request (same validation, same contact.added trigger). Items succeed or fail independently: the response pairs every input index with either the created contact or a typed error, so one duplicate email never fails the whole batch. For larger sets use POST /api/v1/imports/contacts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.records.create_contacts_batch(
        BatchContactsRequest(
            contacts=[
                CreateContactRequest(
                    first_name="some example string", last_name="some example string", email="user@example.com"
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactsBatchErrorBody
```

**Async**

```python
try:
    response = await async_client.records.create_contacts_batch(
        BatchContactsRequest(
            contacts=[
                CreateContactRequest(
                    first_name="some example string", last_name="some example string", email="user@example.com"
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactsBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchContactsRequest](agendaforge_app/models/batch_contacts_request.py) \| [BatchContactsRequestDict](agendaforge_app/models/batch_contacts_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional key for safe retries, retained for 24 hours. Repeating the same request on the same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a different endpoint returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchContactsResponse](agendaforge_app/models/batch_contacts_response.py)</code> -- Per-item results in input order plus a summary. HTTP 200 even when some items fail; inspect results[].status.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[CreateContactsBatchErrorBody](agendaforge_app/errors/create_contacts_batch_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_session(body: CreateSessionRequest | CreateSessionRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Session</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a session on an event owned by the key's organization and fires the session.added trigger. A session must be accepted before it can be scheduled. Supply an accepted-category statusId from this event when assigning a time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.records.create_session(
        CreateSessionRequest(event_id="some example string", title="some example string")
    )
    # TODO: Handle 'response' of type Session
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.records.create_session(
        CreateSessionRequest(event_id="some example string", title="some example string")
    )
    # TODO: Handle 'response' of type Session
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateSessionRequest](agendaforge_app/models/create_session_request.py) \| [CreateSessionRequestDict](agendaforge_app/models/create_session_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional key for safe retries, retained for 24 hours. Repeating the same request on the same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a different endpoint returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Session](agendaforge_app/models/session.py)</code> -- The created session.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[CreateSessionErrorBody](agendaforge_app/errors/create_session_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_sponsor(body: CreateSponsorRequest | CreateSponsorRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Sponsor</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a sponsor on an event owned by the key's organization and fires the sponsor.added trigger.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.records.create_sponsor(
        CreateSponsorRequest(event_id="some example string", name="some example string")
    )
    # TODO: Handle 'response' of type Sponsor
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSponsorErrorBody
```

**Async**

```python
try:
    response = await async_client.records.create_sponsor(
        CreateSponsorRequest(event_id="some example string", name="some example string")
    )
    # TODO: Handle 'response' of type Sponsor
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSponsorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateSponsorRequest](agendaforge_app/models/create_sponsor_request.py) \| [CreateSponsorRequestDict](agendaforge_app/models/create_sponsor_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional key for safe retries, retained for 24 hours. Repeating the same request on the same endpoint returns the original response and sets Idempotent-Replay: true. Reusing the key on a different endpoint returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Sponsor](agendaforge_app/models/sponsor.py)</code> -- The created sponsor.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[CreateSponsorErrorBody](agendaforge_app/errors/create_sponsor_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contacts(*, limit: int | None = 25, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1ContactsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the organization's contacts, newest first. Page with ?limit= (1-100, default 25) and ?cursor= (the previous response's nextCursor). The cursor is opaque; never construct one. Objects match the Contact shape emitted by webhooks and POST /api/v1/contacts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.records.list_contacts()
    # TODO: Handle 'response' of type ApiV1ContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.records.list_contacts()
    # TODO: Handle 'response' of type ApiV1ContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.<br>**Default**: <code>25</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque continuation token from the previous response's nextCursor. Omit for the first page. A malformed cursor answers 400 VALIDATION_ERROR.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV1ContactsResponse](agendaforge_app/models/api_v1_contacts_response.py)</code> -- One page of contacts, newest first.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[ListContactsErrorBody](agendaforge_app/errors/list_contacts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sessions(event_id: str, *, limit: int | None = 25, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1SessionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists sessions on one event owned by the key's organization, newest first. eventId is required; page with ?limit= (1-100, default 25) and ?cursor=. Objects match the Session shape emitted by webhooks and POST /api/v1/sessions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.records.list_sessions("some example string")
    # TODO: Handle 'response' of type ApiV1SessionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsErrorBody
```

**Async**

```python
try:
    response = await async_client.records.list_sessions("some example string")
    # TODO: Handle 'response' of type ApiV1SessionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>str</code> | The event to list within; must be owned by the key's organization (anything else answers 403 FORBIDDEN). |
| <code>limit</code> | <code>int \| None</code> | Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.<br>**Default**: <code>25</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque continuation token from the previous response's nextCursor. Omit for the first page. A malformed cursor answers 400 VALIDATION_ERROR.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV1SessionsResponse](agendaforge_app/models/api_v1_sessions_response.py)</code> -- One page of sessions, newest first.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[ListSessionsErrorBody](agendaforge_app/errors/list_sessions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sponsors(event_id: str, *, limit: int | None = 25, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1SponsorsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists sponsors on one event owned by the key's organization, newest first. eventId is required; page with ?limit= (1-100, default 25) and ?cursor=. Objects match the Sponsor shape emitted by webhooks and POST /api/v1/sponsors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.records.list_sponsors("some example string")
    # TODO: Handle 'response' of type ApiV1SponsorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSponsorsErrorBody
```

**Async**

```python
try:
    response = await async_client.records.list_sponsors("some example string")
    # TODO: Handle 'response' of type ApiV1SponsorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSponsorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>str</code> | The event to list within; must be owned by the key's organization (anything else answers 403 FORBIDDEN). |
| <code>limit</code> | <code>int \| None</code> | Page size, 1-100. Defaults to 25; values above 100 are clamped to 100.<br>**Default**: <code>25</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque continuation token from the previous response's nextCursor. Omit for the first page. A malformed cursor answers 400 VALIDATION_ERROR.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV1SponsorsResponse](agendaforge_app/models/api_v1_sponsors_response.py)</code> -- One page of sponsors, newest first.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[ListSponsorsErrorBody](agendaforge_app/errors/list_sponsors_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksApi

> Source: [WebhooksApi](agendaforge_app/apis/webhooks_api.py)

<details>
<summary><code>def get_trigger_sample(event: WebhookEventOrStr, *, request_options: RequestOptionsOrDict | None = None) -> list[ApiV1TriggersSampleResponse]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns recent records for field mapping in integration builders. Each object matches the payload field of a live webhook delivery exactly; the delivery additionally wraps it in an { event, timestamp, payload } envelope. May be an empty array for a new organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_api.get_trigger_sample(WebhookEvent.CONTACT_ADDED)
    # TODO: Handle 'response' of type list[ApiV1TriggersSampleResponse]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTriggerSampleErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.get_trigger_sample(WebhookEvent.CONTACT_ADDED)
    # TODO: Handle 'response' of type list[ApiV1TriggersSampleResponse]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTriggerSampleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event</code> | <code>[WebhookEventOrStr](agendaforge_app/models/enums/webhook_event.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[ApiV1TriggersSampleResponse](agendaforge_app/models/unions/api_v1_triggers_sample_response.py)&#93;</code> -- Recent records shaped like the corresponding delivery payload (Contact, Session, or Sponsor for their events; submission, review, speaker, and event payloads for the rest).

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[GetTriggerSampleErrorBody](agendaforge_app/errors/get_trigger_sample_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def subscribe_hook(body: ApiV1HooksRequest | ApiV1HooksRequestDict, *, source: SourceOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV1HooksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Re-subscribing the same URL and event is a no-op that returns the existing subscription id. Each delivery POSTs an envelope of the form { event, timestamp, payload }, where payload is the resource object; map payload.* rather than the top level. Deliveries are retried up to 3 times and carry an X-Webhook-Signature header (HMAC-SHA256 of the raw request body, keyed with the endpoint signing secret). This endpoint does not return that secret, so a subscription made here cannot be verified; use a long, unguessable target URL over HTTPS. Webhooks added in the AgendaForge app show their secret once, at creation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_api.subscribe_hook(
        ApiV1HooksRequest(event=WebhookEvent.CONTACT_ADDED, target_url="https://example.com")
    )
    # TODO: Handle 'response' of type ApiV1HooksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SubscribeHookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.subscribe_hook(
        ApiV1HooksRequest(event=WebhookEvent.CONTACT_ADDED, target_url="https://example.com")
    )
    # TODO: Handle 'response' of type ApiV1HooksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SubscribeHookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1HooksRequest](agendaforge_app/models/api_v1_hooks_request.py) \| [ApiV1HooksRequestDict](agendaforge_app/models/api_v1_hooks_request.py)</code> | The request body. |
| <code>source</code> | <code>[SourceOrStr](agendaforge_app/models/enums/source.py) \| None</code> | Tags the platform the subscription belongs to. Anything other than "make" or "n8n" (including omitting the parameter) records "zapier".<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV1HooksResponse](agendaforge_app/models/api_v1_hooks_response.py)</code> -- The subscription id (existing id when re-subscribing).

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[SubscribeHookErrorBody](agendaforge_app/errors/subscribe_hook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unsubscribe_hook(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiV1HooksResponseUnsubscribeHook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Idempotent: deleting an unknown or already-deleted id returns success.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_api.unsubscribe_hook("some example string")
    # TODO: Handle 'response' of type ApiV1HooksResponseUnsubscribeHook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnsubscribeHookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.unsubscribe_hook("some example string")
    # TODO: Handle 'response' of type ApiV1HooksResponseUnsubscribeHook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnsubscribeHookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The subscription id returned by POST /api/v1/hooks. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agendaforge_app/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV1HooksResponseUnsubscribeHook](agendaforge_app/models/api_v1_hooks_response_unsubscribe_hook.py)</code> -- The subscription is gone.

**OnError**: <code>[ApiError](agendaforge_app/core/exceptions.py)&#91;[UnsubscribeHookErrorBody](agendaforge_app/errors/unsubscribe_hook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[Error](agendaforge_app/models/error.py)</code> |
| anything unmapped | <code>[RawError](agendaforge_app/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

