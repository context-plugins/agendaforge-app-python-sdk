<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksApi — operations

Accessor: `client.webhooks_api` · Source: `agendaforge_app/apis/webhooks_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_api.get_trigger_sample

- **Route**: `GET /api/v1/triggers/{event}/sample`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def get_trigger_sample(event: WebhookEventOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event`
- **Params**: `event` — path
- **Returns (parsed)**: `list[ApiV1TriggersSampleResponse]`
- **Returns (raw)**: `ApiResult[list[ApiV1TriggersSampleResponse], GetTriggerSampleErrorBody]`
- **Error**: `GetTriggerSampleErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEventOrStr` | `agendaforge_app/models/enums/webhook_event.py` |
| `ApiV1TriggersSampleResponse` | `agendaforge_app/models/unions/api_v1_triggers_sample_response.py` |
| `GetTriggerSampleErrorBody` | `agendaforge_app/errors/get_trigger_sample_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

### client.webhooks_api.subscribe_hook

- **Route**: `POST /api/v1/hooks`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def subscribe_hook(body: ApiV1HooksRequest | ApiV1HooksRequestDict, *, source: SourceOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `source` — query · `body` — JSON body
- **Returns (parsed)**: `ApiV1HooksResponse`
- **Returns (raw)**: `ApiResult[ApiV1HooksResponse, SubscribeHookErrorBody]`
- **Error**: `SubscribeHookErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1HooksRequest` | `agendaforge_app/models/api_v1_hooks_request.py` |
| `ApiV1HooksRequestDict` | `agendaforge_app/models/api_v1_hooks_request.py` |
| `SourceOrStr` | `agendaforge_app/models/enums/source.py` |
| `ApiV1HooksResponse` | `agendaforge_app/models/api_v1_hooks_response.py` |
| `SubscribeHookErrorBody` | `agendaforge_app/errors/subscribe_hook_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

### client.webhooks_api.unsubscribe_hook

- **Route**: `DELETE /api/v1/hooks/{id}`
- **Auth**: `bearer_api_key` OR `header_api_key`
- **Signature**: `def unsubscribe_hook(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ApiV1HooksResponseUnsubscribeHook`
- **Returns (raw)**: `ApiResult[ApiV1HooksResponseUnsubscribeHook, UnsubscribeHookErrorBody]`
- **Error**: `UnsubscribeHookErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1HooksResponseUnsubscribeHook` | `agendaforge_app/models/api_v1_hooks_response_unsubscribe_hook.py` |
| `UnsubscribeHookErrorBody` | `agendaforge_app/errors/unsubscribe_hook_error.py` |
| `Error` | `agendaforge_app/models/error.py` |

