<!-- Generated file — do not edit; regenerated with the SDK. -->

# Connection — operations

Accessor: `client.connection` · Source: `agendaforge_app/apis/connection.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connection.get_me

- **Route**: `GET /api/v1/me`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def get_me(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ApiV1MeResponse`
- **Returns (raw)**: `ApiResult[ApiV1MeResponse, GetMeErrorBody]`
- **Error**: `GetMeErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1MeResponse` | `agendaforge_app/models/api_v1_me_response.py` |
| `GetMeErrorBody` | `agendaforge_app/errors/get_me_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

