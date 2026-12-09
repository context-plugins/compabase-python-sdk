<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tenders — operations

Accessor: `client.tenders` · Source: `compabase/apis/tenders.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tenders.get_tenders

- **Route**: `GET /tenders`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_tenders(*, status: StatusGetTendersOrStr | None = None, industry: str | None = None, source: SourceGetTendersOrStr | None = None, region: str | None = None, city: str | None = None, postal: str | None = None, kind: Kind1GetTendersOrStr | None = None, value_min: float | None = None, value_max: float | None = None, currency: CurrencyGetTendersOrStr | None = None, limit: LimitGetTendersOrInt | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `industry` — query · `source` — query · `region` — query · `city` — query · `postal` — query · `kind` — query · `value_min` — query · `value_max` — query · `currency` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetTendersErrorBody]`
- **Error**: `GetTendersErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusGetTendersOrStr` | `compabase/models/enums/status_get_tenders.py` |
| `SourceGetTendersOrStr` | `compabase/models/enums/source_get_tenders.py` |
| `Kind1GetTendersOrStr` | `compabase/models/enums/kind1_get_tenders.py` |
| `CurrencyGetTendersOrStr` | `compabase/models/enums/currency_get_tenders.py` |
| `LimitGetTendersOrInt` | `compabase/models/enums/limit_get_tenders.py` |
| `GetTendersErrorBody` | `compabase/errors/get_tenders_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.tenders.get_tenders_awards

- **Route**: `GET /tenders/awards`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_tenders_awards(*, industry: IndustryGetTendersAwardsOrStr | None = None, min_: MinGetTendersAwardsOrInt | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `industry` — query · `min_` — query `min`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetTendersAwardsErrorBody]`
- **Error**: `GetTendersAwardsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndustryGetTendersAwardsOrStr` | `compabase/models/enums/industry_get_tenders_awards.py` |
| `MinGetTendersAwardsOrInt` | `compabase/models/enums/min_get_tenders_awards.py` |
| `GetTendersAwardsErrorBody` | `compabase/errors/get_tenders_awards_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

