<!-- Generated file — do not edit; regenerated with the SDK. -->

# Records — operations

Accessor: `client.records` · Source: `agendaforge_app/apis/records.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.records.create_contact

- **Route**: `POST /api/v1/contacts`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def create_contact(body: CreateContactRequest | CreateContactRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Contact`
- **Returns (raw)**: `ApiResult[Contact, CreateContactErrorBody]`
- **Error**: `CreateContactErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateContactRequest` | `agendaforge_app/models/create_contact_request.py` |
| `CreateContactRequestDict` | `agendaforge_app/models/create_contact_request.py` |
| `Contact` | `agendaforge_app/models/contact.py` |
| `CreateContactErrorBody` | `agendaforge_app/errors/create_contact_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

### client.records.create_contacts_batch

- **Route**: `POST /api/v1/contacts/batch`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def create_contacts_batch(body: BatchContactsRequest | BatchContactsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `BatchContactsResponse`
- **Returns (raw)**: `ApiResult[BatchContactsResponse, CreateContactsBatchErrorBody]`
- **Error**: `CreateContactsBatchErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchContactsRequest` | `agendaforge_app/models/batch_contacts_request.py` |
| `BatchContactsRequestDict` | `agendaforge_app/models/batch_contacts_request.py` |
| `BatchContactsResponse` | `agendaforge_app/models/batch_contacts_response.py` |
| `CreateContactsBatchErrorBody` | `agendaforge_app/errors/create_contacts_batch_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

### client.records.create_session

- **Route**: `POST /api/v1/sessions`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def create_session(body: CreateSessionRequest | CreateSessionRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Session`
- **Returns (raw)**: `ApiResult[Session, CreateSessionErrorBody]`
- **Error**: `CreateSessionErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateSessionRequest` | `agendaforge_app/models/create_session_request.py` |
| `CreateSessionRequestDict` | `agendaforge_app/models/create_session_request.py` |
| `Session` | `agendaforge_app/models/session.py` |
| `CreateSessionErrorBody` | `agendaforge_app/errors/create_session_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

### client.records.create_sponsor

- **Route**: `POST /api/v1/sponsors`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def create_sponsor(body: CreateSponsorRequest | CreateSponsorRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Sponsor`
- **Returns (raw)**: `ApiResult[Sponsor, CreateSponsorErrorBody]`
- **Error**: `CreateSponsorErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateSponsorRequest` | `agendaforge_app/models/create_sponsor_request.py` |
| `CreateSponsorRequestDict` | `agendaforge_app/models/create_sponsor_request.py` |
| `Sponsor` | `agendaforge_app/models/sponsor.py` |
| `CreateSponsorErrorBody` | `agendaforge_app/errors/create_sponsor_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

### client.records.list_contacts

- **Route**: `GET /api/v1/contacts`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def list_contacts(*, limit: int | None = 25, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query
- **Returns (parsed)**: `ApiV1ContactsResponse`
- **Returns (raw)**: `ApiResult[ApiV1ContactsResponse, ListContactsErrorBody]`
- **Error**: `ListContactsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1ContactsResponse` | `agendaforge_app/models/api_v1_contacts_response.py` |
| `ListContactsErrorBody` | `agendaforge_app/errors/list_contacts_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

### client.records.list_sessions

- **Route**: `GET /api/v1/sessions`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def list_sessions(event_id: str, *, limit: int | None = 25, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `event_id` — query `eventId` · `limit` — query · `cursor` — query
- **Returns (parsed)**: `ApiV1SessionsResponse`
- **Returns (raw)**: `ApiResult[ApiV1SessionsResponse, ListSessionsErrorBody]`
- **Error**: `ListSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1SessionsResponse` | `agendaforge_app/models/api_v1_sessions_response.py` |
| `ListSessionsErrorBody` | `agendaforge_app/errors/list_sessions_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

### client.records.list_sponsors

- **Route**: `GET /api/v1/sponsors`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def list_sponsors(event_id: str, *, limit: int | None = 25, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `event_id` — query `eventId` · `limit` — query · `cursor` — query
- **Returns (parsed)**: `ApiV1SponsorsResponse`
- **Returns (raw)**: `ApiResult[ApiV1SponsorsResponse, ListSponsorsErrorBody]`
- **Error**: `ListSponsorsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1SponsorsResponse` | `agendaforge_app/models/api_v1_sponsors_response.py` |
| `ListSponsorsErrorBody` | `agendaforge_app/errors/list_sponsors_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

