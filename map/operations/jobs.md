<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobs — operations

Accessor: `client.jobs` · Source: `agendaforge_app/apis/jobs.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobs.get_job

- **Route**: `GET /api/v1/jobs/{id}`
- **Auth**: `bearer_api_key` OR `header_api_key` OR `bearer_api_key` OR `header_api_key`
- **Signature**: `def get_job(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ApiV1JobsResponse`
- **Returns (raw)**: `ApiResult[ApiV1JobsResponse, GetJobErrorBody]`
- **Error**: `GetJobErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1JobsResponse` | `agendaforge_app/models/unions/api_v1_jobs_response.py` |
| `GetJobErrorBody` | `agendaforge_app/errors/get_job_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

### client.jobs.import_contacts

- **Route**: `POST /api/v1/imports/contacts`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def import_contacts(body: ImportContactsRequest | ImportContactsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `ImportJobAccepted`
- **Returns (raw)**: `ApiResult[ImportJobAccepted, ImportContactsErrorBody]`
- **Error**: `ImportContactsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportContactsRequest` | `agendaforge_app/models/import_contacts_request.py` |
| `ImportContactsRequestDict` | `agendaforge_app/models/import_contacts_request.py` |
| `ImportJobAccepted` | `agendaforge_app/models/import_job_accepted.py` |
| `ImportContactsErrorBody` | `agendaforge_app/errors/import_contacts_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

### client.jobs.import_tickets

- **Route**: `POST /api/v1/imports/tickets`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def import_tickets(body: ImportTicketsRequest | ImportTicketsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `TicketsImportJob`
- **Returns (raw)**: `ApiResult[TicketsImportJob, ImportTicketsErrorBody]`
- **Error**: `ImportTicketsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 402, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportTicketsRequest` | `agendaforge_app/models/import_tickets_request.py` |
| `ImportTicketsRequestDict` | `agendaforge_app/models/import_tickets_request.py` |
| `TicketsImportJob` | `agendaforge_app/models/tickets_import_job.py` |
| `ImportTicketsErrorBody` | `agendaforge_app/errors/import_tickets_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

