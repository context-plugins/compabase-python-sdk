<!-- Generated file — do not edit; regenerated with the SDK. -->

# Registers — operations

Accessor: `client.registers` · Source: `compabase/apis/registers.py` · 35 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.registers.get_ceidg_nip_by_nip_facilities

- **Route**: `GET /ceidg/nip/{nip}/facilities`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_ceidg_nip_by_nip_facilities(nip: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `nip`
- **Params**: `nip` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCeidgNipByNipFacilitiesErrorBody]`
- **Error**: `GetCeidgNipByNipFacilitiesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCeidgNipByNipFacilitiesErrorBody` | `compabase/errors/get_ceidg_nip_by_nip_facilities_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_ceidg_nip_by_nip_market_environment

- **Route**: `GET /ceidg/nip/{nip}/market-environment`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_ceidg_nip_by_nip_market_environment(nip: str, *, lang: LangVariantImzanoOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `nip`
- **Params**: `nip` — path · `lang` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCeidgNipByNipMarketEnvironmentErrorBody]`
- **Error**: `GetCeidgNipByNipMarketEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401] · `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `LangVariantImzanoOrStr` | `compabase/models/enums/lang_variant_imzano.py` |
| `GetCeidgNipByNipMarketEnvironmentErrorBody` | `compabase/errors/get_ceidg_nip_by_nip_market_environment_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_ceidg_nip_by_nip_nfz_queues

- **Route**: `GET /ceidg/nip/{nip}/nfz-queues`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_ceidg_nip_by_nip_nfz_queues(nip: str, *, service: str | None = None, town: str | None = None, limit: int | None = 50, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `nip`
- **Params**: `nip` — path · `service` — query · `town` — query · `limit` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCeidgNipByNipNfzQueuesErrorBody]`
- **Error**: `GetCeidgNipByNipNfzQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCeidgNipByNipNfzQueuesErrorBody` | `compabase/errors/get_ceidg_nip_by_nip_nfz_queues_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_ceidg_nip_by_nip_procurement_counterparties

- **Route**: `GET /ceidg/nip/{nip}/procurement-counterparties`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_ceidg_nip_by_nip_procurement_counterparties(nip: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `nip`
- **Params**: `nip` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCeidgNipByNipProcurementCounterpartiesErrorBody]`
- **Error**: `GetCeidgNipByNipProcurementCounterpartiesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCeidgNipByNipProcurementCounterpartiesErrorBody` | `compabase/errors/get_ceidg_nip_by_nip_procurement_counterparties_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_ceidg_nip_by_nip_transport_licenses

- **Route**: `GET /ceidg/nip/{nip}/transport-licenses`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_ceidg_nip_by_nip_transport_licenses(nip: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `nip`
- **Params**: `nip` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCeidgNipByNipTransportLicensesErrorBody]`
- **Error**: `GetCeidgNipByNipTransportLicensesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCeidgNipByNipTransportLicensesErrorBody` | `compabase/errors/get_ceidg_nip_by_nip_transport_licenses_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_ceidg_nip_by_nip_website_facts

- **Route**: `GET /ceidg/nip/{nip}/website-facts`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_ceidg_nip_by_nip_website_facts(nip: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `nip`
- **Params**: `nip` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCeidgNipByNipWebsiteFactsErrorBody]`
- **Error**: `GetCeidgNipByNipWebsiteFactsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCeidgNipByNipWebsiteFactsErrorBody` | `compabase/errors/get_ceidg_nip_by_nip_website_facts_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_articles

- **Route**: `GET /companies/krs/{krs}/articles`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_articles(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.registers.get_companies_krs_by_krs_beneficiaries

- **Route**: `GET /companies/krs/{krs}/beneficiaries`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_beneficiaries(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsBeneficiariesErrorBody]`
- **Error**: `GetCompaniesKrsByKrsBeneficiariesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsBeneficiariesErrorBody` | `compabase/errors/get_companies_krs_by_krs_beneficiaries_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_corporate_tax

- **Route**: `GET /companies/krs/{krs}/corporate-tax`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_corporate_tax(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCompaniesKrsByKrsCorporateTaxErrorBody]`
- **Error**: `GetCompaniesKrsByKrsCorporateTaxErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompaniesKrsByKrsCorporateTaxErrorBody` | `compabase/errors/get_companies_krs_by_krs_corporate_tax_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_court_gazette

- **Route**: `GET /companies/krs/{krs}/court-gazette`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_court_gazette(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsCourtGazetteErrorBody]`
- **Error**: `GetCompaniesKrsByKrsCourtGazetteErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsCourtGazetteErrorBody` | `compabase/errors/get_companies_krs_by_krs_court_gazette_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_energy_licenses

- **Route**: `GET /companies/krs/{krs}/energy-licenses`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_energy_licenses(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsEnergyLicensesErrorBody]`
- **Error**: `GetCompaniesKrsByKrsEnergyLicensesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsEnergyLicensesErrorBody` | `compabase/errors/get_companies_krs_by_krs_energy_licenses_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_eu_funds

- **Route**: `GET /companies/krs/{krs}/eu-funds`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_eu_funds(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsEuFundsErrorBody]`
- **Error**: `GetCompaniesKrsByKrsEuFundsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsEuFundsErrorBody` | `compabase/errors/get_companies_krs_by_krs_eu_funds_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_eu_grants

- **Route**: `GET /companies/krs/{krs}/eu-grants`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_eu_grants(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsEuGrantsErrorBody]`
- **Error**: `GetCompaniesKrsByKrsEuGrantsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsEuGrantsErrorBody` | `compabase/errors/get_companies_krs_by_krs_eu_grants_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_facilities

- **Route**: `GET /companies/krs/{krs}/facilities`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_facilities(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCompaniesKrsByKrsFacilitiesErrorBody]`
- **Error**: `GetCompaniesKrsByKrsFacilitiesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompaniesKrsByKrsFacilitiesErrorBody` | `compabase/errors/get_companies_krs_by_krs_facilities_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_filing_timeliness

- **Route**: `GET /companies/krs/{krs}/filing-timeliness`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_filing_timeliness(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsFilingTimelinessErrorBody]`
- **Error**: `GetCompaniesKrsByKrsFilingTimelinessErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsFilingTimelinessErrorBody` | `compabase/errors/get_companies_krs_by_krs_filing_timeliness_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_financial_licenses

- **Route**: `GET /companies/krs/{krs}/financial-licenses`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_financial_licenses(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsFinancialLicensesErrorBody]`
- **Error**: `GetCompaniesKrsByKrsFinancialLicensesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsFinancialLicensesErrorBody` | `compabase/errors/get_companies_krs_by_krs_financial_licenses_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_gpw

- **Route**: `GET /companies/krs/{krs}/gpw`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_gpw(krs: str, *, include: str | None = None, series_limit: int | None = 250, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path · `include` — query · `series_limit` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCompaniesKrsByKrsGpwErrorBody]`
- **Error**: `GetCompaniesKrsByKrsGpwErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompaniesKrsByKrsGpwErrorBody` | `compabase/errors/get_companies_krs_by_krs_gpw_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_insolvency

- **Route**: `GET /companies/krs/{krs}/insolvency`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_insolvency(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsInsolvencyErrorBody]`
- **Error**: `GetCompaniesKrsByKrsInsolvencyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsInsolvencyErrorBody` | `compabase/errors/get_companies_krs_by_krs_insolvency_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_market_environment

- **Route**: `GET /companies/krs/{krs}/market-environment`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_market_environment(krs: str, *, lang: LangVariantImzanoOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path · `lang` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCompaniesKrsByKrsMarketEnvironmentErrorBody]`
- **Error**: `GetCompaniesKrsByKrsMarketEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `LangVariantImzanoOrStr` | `compabase/models/enums/lang_variant_imzano.py` |
| `GetCompaniesKrsByKrsMarketEnvironmentErrorBody` | `compabase/errors/get_companies_krs_by_krs_market_environment_error.py` |

### client.registers.get_companies_krs_by_krs_nfz_contracts

- **Route**: `GET /companies/krs/{krs}/nfz-contracts`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_nfz_contracts(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCompaniesKrsByKrsNfzContractsErrorBody]`
- **Error**: `GetCompaniesKrsByKrsNfzContractsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompaniesKrsByKrsNfzContractsErrorBody` | `compabase/errors/get_companies_krs_by_krs_nfz_contracts_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_nfz_queues

- **Route**: `GET /companies/krs/{krs}/nfz-queues`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_nfz_queues(krs: str, *, service: str | None = None, town: str | None = None, limit: int | None = 50, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path · `service` — query · `town` — query · `limit` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCompaniesKrsByKrsNfzQueuesErrorBody]`
- **Error**: `GetCompaniesKrsByKrsNfzQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompaniesKrsByKrsNfzQueuesErrorBody` | `compabase/errors/get_companies_krs_by_krs_nfz_queues_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_procurement_counterparties

- **Route**: `GET /companies/krs/{krs}/procurement-counterparties`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_procurement_counterparties(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsProcurementCounterpartiesErrorBody]`
- **Error**: `GetCompaniesKrsByKrsProcurementCounterpartiesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsProcurementCounterpartiesErrorBody` | `compabase/errors/get_companies_krs_by_krs_procurement_counterparties_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_procurement_disputes

- **Route**: `GET /companies/krs/{krs}/procurement-disputes`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_procurement_disputes(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.registers.get_companies_krs_by_krs_public_aid

- **Route**: `GET /companies/krs/{krs}/public-aid`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_public_aid(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsPublicAidErrorBody]`
- **Error**: `GetCompaniesKrsByKrsPublicAidErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsPublicAidErrorBody` | `compabase/errors/get_companies_krs_by_krs_public_aid_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_public_benefit

- **Route**: `GET /companies/krs/{krs}/public-benefit`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_public_benefit(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCompaniesKrsByKrsPublicBenefitErrorBody]`
- **Error**: `GetCompaniesKrsByKrsPublicBenefitErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompaniesKrsByKrsPublicBenefitErrorBody` | `compabase/errors/get_companies_krs_by_krs_public_benefit_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_public_contracts

- **Route**: `GET /companies/krs/{krs}/public-contracts`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_public_contracts(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.registers.get_companies_krs_by_krs_rail_punctuality

- **Route**: `GET /companies/krs/{krs}/rail-punctuality`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_rail_punctuality(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.registers.get_companies_krs_by_krs_real_estate

- **Route**: `GET /companies/krs/{krs}/real-estate`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_real_estate(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsRealEstateErrorBody]`
- **Error**: `GetCompaniesKrsByKrsRealEstateErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsRealEstateErrorBody` | `compabase/errors/get_companies_krs_by_krs_real_estate_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_sanctions

- **Route**: `GET /companies/krs/{krs}/sanctions`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_sanctions(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsSanctionsResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsSanctionsResponse, GetCompaniesKrsByKrsSanctionsErrorBody]`
- **Error**: `GetCompaniesKrsByKrsSanctionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsSanctionsResponse` | `compabase/models/companies_krs_sanctions_response.py` |
| `GetCompaniesKrsByKrsSanctionsErrorBody` | `compabase/errors/get_companies_krs_by_krs_sanctions_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_secured_liabilities

- **Route**: `GET /companies/krs/{krs}/secured-liabilities`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_secured_liabilities(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsSecuredLiabilitiesErrorBody]`
- **Error**: `GetCompaniesKrsByKrsSecuredLiabilitiesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsSecuredLiabilitiesErrorBody` | `compabase/errors/get_companies_krs_by_krs_secured_liabilities_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_tenders

- **Route**: `GET /companies/krs/{krs}/tenders`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_tenders(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsTendersErrorBody]`
- **Error**: `GetCompaniesKrsByKrsTendersErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsTendersErrorBody` | `compabase/errors/get_companies_krs_by_krs_tenders_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_trademarks

- **Route**: `GET /companies/krs/{krs}/trademarks`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_trademarks(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.registers.get_companies_krs_by_krs_transport_licenses

- **Route**: `GET /companies/krs/{krs}/transport-licenses`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_transport_licenses(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCompaniesKrsByKrsTransportLicensesErrorBody]`
- **Error**: `GetCompaniesKrsByKrsTransportLicensesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompaniesKrsByKrsTransportLicensesErrorBody` | `compabase/errors/get_companies_krs_by_krs_transport_licenses_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_waste_registry

- **Route**: `GET /companies/krs/{krs}/waste-registry`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_waste_registry(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `CompaniesKrsBeneficiariesResponse`
- **Returns (raw)**: `ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsWasteRegistryErrorBody]`
- **Error**: `GetCompaniesKrsByKrsWasteRegistryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesKrsBeneficiariesResponse` | `compabase/models/companies_krs_beneficiaries_response.py` |
| `GetCompaniesKrsByKrsWasteRegistryErrorBody` | `compabase/errors/get_companies_krs_by_krs_waste_registry_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

### client.registers.get_companies_krs_by_krs_website_facts

- **Route**: `GET /companies/krs/{krs}/website-facts`
- **Auth**: `api_key_auth` OR `bearer_auth`
- **Signature**: `def get_companies_krs_by_krs_website_facts(krs: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `krs`
- **Params**: `krs` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetCompaniesKrsByKrsWebsiteFactsErrorBody]`
- **Error**: `GetCompaniesKrsByKrsWebsiteFactsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompaniesKrsByKrsWebsiteFactsErrorBody` | `compabase/errors/get_companies_krs_by_krs_website_facts_error.py` |
| `ErrorResponse` | `compabase/models/error_response.py` |

