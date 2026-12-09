from __future__ import annotations

from typing import Any

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.get_ceidg_nip_by_nip_facilities_error import (
    GetCeidgNipByNipFacilitiesErrorBody,
    get_ceidg_nip_by_nip_facilities_error_mapper,
)
from ..errors.get_ceidg_nip_by_nip_market_environment_error import (
    GetCeidgNipByNipMarketEnvironmentErrorBody,
    get_ceidg_nip_by_nip_market_environment_error_mapper,
)
from ..errors.get_ceidg_nip_by_nip_nfz_queues_error import (
    GetCeidgNipByNipNfzQueuesErrorBody,
    get_ceidg_nip_by_nip_nfz_queues_error_mapper,
)
from ..errors.get_ceidg_nip_by_nip_procurement_counterparties_error import (
    GetCeidgNipByNipProcurementCounterpartiesErrorBody,
    get_ceidg_nip_by_nip_procurement_counterparties_error_mapper,
)
from ..errors.get_ceidg_nip_by_nip_transport_licenses_error import (
    GetCeidgNipByNipTransportLicensesErrorBody,
    get_ceidg_nip_by_nip_transport_licenses_error_mapper,
)
from ..errors.get_ceidg_nip_by_nip_website_facts_error import (
    GetCeidgNipByNipWebsiteFactsErrorBody,
    get_ceidg_nip_by_nip_website_facts_error_mapper,
)
from ..errors.get_companies_krs_by_krs_beneficiaries_error import (
    GetCompaniesKrsByKrsBeneficiariesErrorBody,
    get_companies_krs_by_krs_beneficiaries_error_mapper,
)
from ..errors.get_companies_krs_by_krs_corporate_tax_error import (
    GetCompaniesKrsByKrsCorporateTaxErrorBody,
    get_companies_krs_by_krs_corporate_tax_error_mapper,
)
from ..errors.get_companies_krs_by_krs_court_gazette_error import (
    GetCompaniesKrsByKrsCourtGazetteErrorBody,
    get_companies_krs_by_krs_court_gazette_error_mapper,
)
from ..errors.get_companies_krs_by_krs_energy_licenses_error import (
    GetCompaniesKrsByKrsEnergyLicensesErrorBody,
    get_companies_krs_by_krs_energy_licenses_error_mapper,
)
from ..errors.get_companies_krs_by_krs_eu_funds_error import (
    GetCompaniesKrsByKrsEuFundsErrorBody,
    get_companies_krs_by_krs_eu_funds_error_mapper,
)
from ..errors.get_companies_krs_by_krs_eu_grants_error import (
    GetCompaniesKrsByKrsEuGrantsErrorBody,
    get_companies_krs_by_krs_eu_grants_error_mapper,
)
from ..errors.get_companies_krs_by_krs_facilities_error import (
    GetCompaniesKrsByKrsFacilitiesErrorBody,
    get_companies_krs_by_krs_facilities_error_mapper,
)
from ..errors.get_companies_krs_by_krs_filing_timeliness_error import (
    GetCompaniesKrsByKrsFilingTimelinessErrorBody,
    get_companies_krs_by_krs_filing_timeliness_error_mapper,
)
from ..errors.get_companies_krs_by_krs_financial_licenses_error import (
    GetCompaniesKrsByKrsFinancialLicensesErrorBody,
    get_companies_krs_by_krs_financial_licenses_error_mapper,
)
from ..errors.get_companies_krs_by_krs_gpw_error import (
    GetCompaniesKrsByKrsGpwErrorBody,
    get_companies_krs_by_krs_gpw_error_mapper,
)
from ..errors.get_companies_krs_by_krs_insolvency_error import (
    GetCompaniesKrsByKrsInsolvencyErrorBody,
    get_companies_krs_by_krs_insolvency_error_mapper,
)
from ..errors.get_companies_krs_by_krs_market_environment_error import (
    GetCompaniesKrsByKrsMarketEnvironmentErrorBody,
    get_companies_krs_by_krs_market_environment_error_mapper,
)
from ..errors.get_companies_krs_by_krs_nfz_contracts_error import (
    GetCompaniesKrsByKrsNfzContractsErrorBody,
    get_companies_krs_by_krs_nfz_contracts_error_mapper,
)
from ..errors.get_companies_krs_by_krs_nfz_queues_error import (
    GetCompaniesKrsByKrsNfzQueuesErrorBody,
    get_companies_krs_by_krs_nfz_queues_error_mapper,
)
from ..errors.get_companies_krs_by_krs_procurement_counterparties_error import (
    GetCompaniesKrsByKrsProcurementCounterpartiesErrorBody,
    get_companies_krs_by_krs_procurement_counterparties_error_mapper,
)
from ..errors.get_companies_krs_by_krs_public_aid_error import (
    GetCompaniesKrsByKrsPublicAidErrorBody,
    get_companies_krs_by_krs_public_aid_error_mapper,
)
from ..errors.get_companies_krs_by_krs_public_benefit_error import (
    GetCompaniesKrsByKrsPublicBenefitErrorBody,
    get_companies_krs_by_krs_public_benefit_error_mapper,
)
from ..errors.get_companies_krs_by_krs_real_estate_error import (
    GetCompaniesKrsByKrsRealEstateErrorBody,
    get_companies_krs_by_krs_real_estate_error_mapper,
)
from ..errors.get_companies_krs_by_krs_sanctions_error import (
    GetCompaniesKrsByKrsSanctionsErrorBody,
    get_companies_krs_by_krs_sanctions_error_mapper,
)
from ..errors.get_companies_krs_by_krs_secured_liabilities_error import (
    GetCompaniesKrsByKrsSecuredLiabilitiesErrorBody,
    get_companies_krs_by_krs_secured_liabilities_error_mapper,
)
from ..errors.get_companies_krs_by_krs_tenders_error import (
    GetCompaniesKrsByKrsTendersErrorBody,
    get_companies_krs_by_krs_tenders_error_mapper,
)
from ..errors.get_companies_krs_by_krs_transport_licenses_error import (
    GetCompaniesKrsByKrsTransportLicensesErrorBody,
    get_companies_krs_by_krs_transport_licenses_error_mapper,
)
from ..errors.get_companies_krs_by_krs_waste_registry_error import (
    GetCompaniesKrsByKrsWasteRegistryErrorBody,
    get_companies_krs_by_krs_waste_registry_error_mapper,
)
from ..errors.get_companies_krs_by_krs_website_facts_error import (
    GetCompaniesKrsByKrsWebsiteFactsErrorBody,
    get_companies_krs_by_krs_website_facts_error_mapper,
)
from ..models.companies_krs_beneficiaries_response import CompaniesKrsBeneficiariesResponse
from ..models.companies_krs_sanctions_response import CompaniesKrsSanctionsResponse
from ..models.enums.lang_variant_imzano import LangVariantImzanoOrStr
from ..server.server import Server


class Registers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RegistersWithRawResponse(client, server, auth)

    def get_ceidg_nip_by_nip_facilities(
        self, nip: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Pharmacies and pharmacy points from the Pharmacy Register (Centrum e-Zdrowia) and schools, kindergartens and
        other educational institutions from RSPO run by the company: counts, number of students, number of towns and the
        list of facilities with address and status. Same data as MCP ``get_company_facilities``. One request = one API
        call from the monthly quota.

        Args:
            nip: 10-digit NIP of a sole proprietorship (CEIDG).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Facilities (null when the company runs none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_ceidg_nip_by_nip_facilities(nip, request_options=request_options))

    def get_ceidg_nip_by_nip_market_environment(
        self,
        nip: str,
        *,
        lang: LangVariantImzanoOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Same as ``/companies/krs/{krs}/market-environment`` for sole proprietors (CEIDG) with a public profile,
        matched by the main PKD class (PKD 2007 or PKD 2025). Indicators include the latest-month GUS retail price of
        what the industry sells (e.g. a men's haircut for hairdressers, a 5 km taxi ride for taxi drivers, bread for
        bakeries). Same data as MCP ``get_company_market_environment`` called with ``nip``. One request = one API call
        from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            lang: Language of summary, headlines and observations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market environment.

        Raises:
            ApiError: Missing, invalid, or revoked API key. No public sole-proprietor profile for this NIP or no
                statistics for its industry. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_ceidg_nip_by_nip_market_environment(
                nip, lang=lang, request_options=request_options
            ),
        )

    def get_ceidg_nip_by_nip_nfz_queues(
        self,
        nip: str,
        *,
        service: str | None = None,
        town: str | None = None,
        limit: int | None = 50,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """NFZ (National Health Fund) waiting lists of a healthcare provider by NIP (sole proprietors and any other
        provider) from the NFZ "Terminy leczenia" API: every NFZ-funded service it runs a waiting list for, per location
        — NFZ forecast waiting time (stable and urgent case), people waiting, average wait, address, phone, children,
        accessibility. Sorted by shortest wait. Refreshed twice a week. The forecast is not a booking. Same data as MCP
        ``get_company_nfz_queues``.

        Args:
            nip: Value sent with the request.
            service: Filter by a fragment of the service name (diacritics optional), e.g. ``okulist``, ``ortoped``,
                ``rezonans``.
            town: Filter by town or district, e.g. ``Poznań``.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NFZ waiting lists for the NIP.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_ceidg_nip_by_nip_nfz_queues(
                nip, service=service, town=town, limit=limit, request_options=request_options
            ),
        )

    def get_ceidg_nip_by_nip_procurement_counterparties(
        self, nip: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Buyers, contractors and consortium partners of a company or a sole proprietor (public CEIDG profile) by NIP,
        from BZP, TED and CRU. Same data as MCP ``get_company_procurement_counterparties``. One request = one API call
        from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparties.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_ceidg_nip_by_nip_procurement_counterparties(
                nip, request_options=request_options
            ),
        )

    def get_ceidg_nip_by_nip_transport_licenses(
        self, nip: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Same as ``/companies/krs/{krs}/transport-licenses`` for sole proprietors with a public profile (and any
        company) by NIP. Same data as MCP ``get_company_transport_licenses``. One request = one API call from the
        monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            KREPTD licences and permits; 404 when the NIP is not in KREPTD.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_ceidg_nip_by_nip_transport_licenses(nip, request_options=request_options)
        )

    def get_ceidg_nip_by_nip_website_facts(
        self, nip: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Same as ``/companies/krs/{krs}/website-facts`` for sole proprietors with a public profile (and any company)
        by NIP. Same data as MCP ``get_company_website_facts``. One request = one API call from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Website facts.

        Raises:
            ApiError: Resource not found. Missing, invalid, or revoked API key. Rate limit (120 requests per minute per
                key) or monthly quota exceeded. ``Retry-After`` says how many seconds to wait before retrying. ``error``
                is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_ceidg_nip_by_nip_website_facts(nip, request_options=request_options))

    def get_companies_krs_by_krs_articles(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Full text of the company's latest articles of association or statute (umowa spółki / statut) from the KRS
        register files (RAR, Repozytorium Akt Rejestrowych), with document metadata. ``doc`` and ``text`` are null when
        the document is not available. Same data as MCP ``get_company_articles``. One request = one API call from the
        monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Latest articles of association / statute.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_companies_krs_by_krs_articles(krs, request_options=request_options))

    def get_companies_krs_by_krs_beneficiaries(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Beneficial owners of a KRS company from the Central Register of Beneficial Owners (CRBR) — name, nationality,
        country of residence and nature/extent of control. PESEL is never returned (birth year only). Sole proprietors
        are not in CRBR. Same data as MCP ``get_company_beneficiaries``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            CRBR filing with the list of beneficial owners.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_beneficiaries(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_corporate_tax(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Individual CIT data published by the Ministry of Finance for the largest taxpayers (revenue above EUR 50
        million) and tax capital groups: revenue, costs, income, loss, tax base and tax due per year (PLN with EUR/USD),
        effective rate and national rank by tax due. Revenue, costs and income are tax-return categories, not accounting
        figures, so they differ from the financial statement. Same data as MCP ``get_company_corporate_tax``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            CIT data (null when the company is not in the published lists).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_corporate_tax(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_court_gazette(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Notices about the company published in the Court and Commercial Gazette (Monitor Sądowy i Gospodarczy) —
        creditor calls, dissolution, mergers, liquidation, transformations — matched by KRS or NIP. Same data as MCP
        ``get_company_court_gazette``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            MSiG notices, newest first.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_court_gazette(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_energy_licenses(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Energy Regulatory Office (URE) concessions — electricity, gas, heat and liquid fuels — with validity dates
        and pending applications. Keyed by the company's NIP. Same data as MCP ``get_company_energy_licenses``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            URE concessions (null when the company holds none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_energy_licenses(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_eu_funds(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """EU cohesion-fund projects (Fundusze Europejskie, official MFiPR project lists) — programme, EU co-financing,
        total value and dates. Keyed by NIP. Not TED procurement, not FTS Commission grants, not SUDOP state aid. Same
        data as MCP ``get_company_eu_funds``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            European Funds projects of the company.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_companies_krs_by_krs_eu_funds(krs, request_options=request_options))

    def get_companies_krs_by_krs_eu_grants(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """European Commission Financial Transparency System awards — Horizon, LIFE, Erasmus+ and other direct/indirect
        management grants and contracts. Keyed by NIP (VAT). Same data as MCP ``get_company_procurement``. One request =
        one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            FTS awards of the company.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_companies_krs_by_krs_eu_grants(krs, request_options=request_options))

    def get_companies_krs_by_krs_facilities(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Pharmacies and pharmacy points from the Pharmacy Register (Centrum e-Zdrowia) and schools, kindergartens and
        other educational institutions from RSPO run by the company: counts, number of students, number of towns and the
        list of facilities with address and status. Same data as MCP ``get_company_facilities``. One request = one API
        call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Facilities (null when the company runs none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_companies_krs_by_krs_facilities(krs, request_options=request_options))

    def get_companies_krs_by_krs_filing_timeliness(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """For each recent financial year: period end, the date the annual financial statement was filed (KRS register
        entries and the Financial Document Repository), the statutory deadline (year end + 6 months + 15 days; +3 months
        for 2019–2020), days late or not filed, and whether a statutory auditor's report was filed. Also
        ``overdue_year`` when the latest statement is past its deadline and missing. Same data as MCP
        ``get_company_filing_timeliness``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Filing timeliness (null when the company has never filed a financial statement).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_filing_timeliness(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_financial_licenses(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Polish Financial Supervision Authority (KNF) registers — licences and entries of banks, payment / e-money
        institutions, investment firms, insurers, lending institutions and agents, with KNF number, status,
        registration, decision and strike-off dates and services. Keyed by NIP. Same data as MCP
        ``get_company_financial_supervision``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            KNF entries (null when the company has none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_financial_licenses(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_gpw(
        self,
        krs: str,
        *,
        include: str | None = None,
        series_limit: int | None = 250,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Listing snapshot for a KRS company matched to GPW Main Market, NewConnect, or GlobalConnect: ticker, ISIN,
        last close and change, market cap, shares, EPS, P/E, dividend and yield, plus a few recent daily bars. Quotes
        delayed ~15 minutes, in PLN.

        Not an official GPW licensed feed. ``gpw`` is ``null`` when the company is not listed / not matched.

        Optional history (still capped — never the full MAX chart):
        - ``include=series`` — daily OHLCV, default 250 bars, max 2000 (``series_limit``)
        - ``include=intraday`` — 1-minute bars for the last 10 calendar days
        - combine as ``include=series,intraday``

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            include: Comma-separated extras. Supported values ``series``, ``intraday``.
            series_limit: Daily bars when ``include`` contains ``series``. Ignored otherwise.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Listing snapshot (``gpw`` may be null).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_gpw(
                krs, include=include, series_limit=series_limit, request_options=request_options
            ),
        )

    def get_companies_krs_by_krs_insolvency(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Bankruptcy and restructuring proceedings from the National Debtor Register (Krajowy Rejestr Zadłużonych,
        KRZ): case numbers, court, proceeding type and status, key dates. Same data as MCP
        ``get_company_debt_registry``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            KRZ proceedings of the company.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_companies_krs_by_krs_insolvency(krs, request_options=request_options))

    def get_companies_krs_by_krs_market_environment(
        self,
        krs: str,
        *,
        lang: LangVariantImzanoOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Market environment of the company's industry, matched by its NAICS classification (else PKD 2007 class) and
        offer (CPV): a one-sentence ``summary`` with ``tone`` (favourable, unfavourable, mixed, stable) and up to 4
        strongest, non-overlapping ``indicators``. Each indicator has a ``headline``, a concrete ``observation`` with
        figures, ``impact`` on the company (positive, negative, neutral), ``source``, ``unit`` and the time ``series``.
        Indicators: revenue growth and median net margin of comparable companies computed from KRS financial statements
        (yearly), demand (sales or services volume, output), prices and bankruptcies from Monitly (Eurostat, GUS;
        monthly or quarterly), retail prices of what the company offers. Texts in ``lang`` (pl, en, de; default pl).
        ``market_environment`` is null when no statistics match the company's industry. Same data as MCP
        ``get_company_market_environment``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            lang: Language of summary, headlines and observations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market environment (null when no statistics match the company's industry).

        Raises:
            ApiError: Company not found. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_market_environment(
                krs, lang=lang, request_options=request_options
            ),
        )

    def get_companies_krs_by_krs_nfz_contracts(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """NFZ (National Health Fund) contracts of a healthcare provider — contract value per year since 2008, types of
        care with NFZ branch and the largest contracts (PLN). Keyed by the company's NIP. Same data as MCP
        ``get_company_nfz_contracts``.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NFZ contracts (``nfz`` is null when the company has no NFZ contracts).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_nfz_contracts(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_nfz_queues(
        self,
        krs: str,
        *,
        service: str | None = None,
        town: str | None = None,
        limit: int | None = 50,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """NFZ (National Health Fund) waiting lists of a healthcare provider from the NFZ "Terminy leczenia" API: every
        NFZ-funded service it runs a waiting list for, per location — NFZ forecast waiting time (stable and urgent
        case), people waiting, average wait, address, phone, children, accessibility. Sorted by shortest wait. Refreshed
        twice a week. The forecast is not a booking. Same data as MCP ``get_company_nfz_queues``.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            service: Filter by a fragment of the service name (diacritics optional), e.g. ``okulist``, ``ortoped``,
                ``rezonans``.
            town: Filter by town or district, e.g. ``Poznań``.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NFZ waiting lists (``queues`` is null when the provider has none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_nfz_queues(
                krs, service=service, town=town, limit=limit, request_options=request_options
            ),
        )

    def get_companies_krs_by_krs_procurement_counterparties(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Buyers the company most often wins public contracts from, contractors it most often awards contracts to, and
        consortium partners — from BZP, TED and CRU. Each with KRS (when known), number of contracts, total value
        (PLN/EUR/USD) and years; top 20 per role plus totals. Same data as MCP
        ``get_company_procurement_counterparties``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparties (null when the company has no public procurement).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_procurement_counterparties(
                krs, request_options=request_options
            ),
        )

    def get_companies_krs_by_krs_procurement_disputes(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """National Appeal Chamber (Krajowa Izba Odwoławcza, KIO) rulings in public procurement disputes involving the
        company: appeal counts by outcome (upheld, dismissed, discontinued, rejected), cases as participant or
        contracting authority, and the list of rulings with case number, date, role, outcome, counterparty, topic and
        link. Same data as MCP ``get_company_procurement_disputes``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            KIO rulings (null when none are on record).

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_procurement_disputes(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_public_aid(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Public aid and de minimis aid from SUDOP (UOKiK) — full case list with amount, grantor, aid measure, purpose
        and date. Keyed by NIP. Same data as MCP ``get_company_public_aid``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Public aid cases of the company.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_companies_krs_by_krs_public_aid(krs, request_options=request_options))

    def get_companies_krs_by_krs_public_benefit(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Whether the organisation is on the NIW-CRSO list of public benefit organisations eligible for 1.5% of
        personal income tax, and the amounts transferred by tax offices per year with approximate number of donors,
        national and regional rank and year-on-year change. Same data as MCP ``get_company_public_benefit``. One request
        = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OPP data (null when the organisation is neither listed nor received transfers).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_public_benefit(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_public_contracts(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Contracts the company signed with public-sector bodies as contractor, from the Central Register of Contracts
        (CRU, Ministry of Finance): counts, total value in PLN/USD/EUR, number of buyers, top buyers and the list of
        contracts with date, subject (with EN/DE translation), value, buyer, status and link. Same data as MCP
        ``get_company_public_contracts``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Public contracts (null when none are on record).

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_public_contracts(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_rail_punctuality(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Train punctuality of a passenger rail carrier from PKP PLK open rail data (last 30 days): runs, share on time
        (arrival at the final station under 6 minutes late, as in UTK statistics), average delay, cancellations,
        comparison with all carriers in Poland and rank, day-by-day series, punctuality by category/line, worst trains
        and runs, other carriers. ``rail_punctuality`` is null for companies that are not rail carriers. Same data as
        MCP ``get_company_rail_punctuality``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Train punctuality (null when the company is not a rail carrier).

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_rail_punctuality(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_real_estate(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Company real estate from the latest financial statement (period ending 2025+): land incl. perpetual usufruct,
        buildings and premises, investment property (book values in PLN/EUR/USD), plus properties named as mortgage
        collateral (address, land-register KW numbers, creditor). Micro and small entities have no such breakdown. Same
        data as MCP ``get_company_real_estate``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Real estate (null when the balance sheet shows none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_real_estate(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_sanctions(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsSanctionsResponse:
        """Sanctions and PEP screening for a KRS company.

        Entries with ``kind: entity`` (or no ``kind``) are the company itself on a sanctions list (MSWiA, EU, US, UK,
        World Bank), matched by KRS, NIP or REGON: the name on the list, listed and removed dates, restrictive measures
        and the legal grounds. Polish text stays in ``measures`` / ``justification``; English and German are in
        ``measures_i18n`` / ``justification_i18n``.

        Entries with ``kind: person`` are board members, proxies, owners and beneficial owners matched to sanctions
        lists (EU, UN, US, UK, MSWiA) or to PEP sources (Sejm, Wikidata, boards of companies majority-owned by the State
        Treasury): ``list_kind``, ``confidence``, the role in the company and public positions.

        ``sanctions`` is ``null`` when nothing matched.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sanctions and PEP payload. ``sanctions`` is null when nothing matched.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_companies_krs_by_krs_sanctions(krs, request_options=request_options))

    def get_companies_krs_by_krs_secured_liabilities(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Secured liabilities disclosed in the notes to the latest financial statement (period ending 2025+):
        mortgages, registered / financial pledges, transfers of ownership, assignments — with creditor, amount, secured
        debt, asset and land-register (KW) numbers. Same data as MCP ``get_company_secured_liabilities``. One request =
        one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Secured liabilities (null when nothing is disclosed).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_secured_liabilities(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_tenders(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Public procurement of one company: national tenders from the Public Procurement Bulletin (BZP) and
        EU-threshold tenders from TED — as contractor (awards won) and as contracting authority. Returns ``national``
        and ``eu`` blocks. Same data as MCP ``get_company_public_tenders / get_company_eu_tenders``. One request = one
        API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            ``national`` (BZP) and ``eu`` (TED) procurement of the company.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_companies_krs_by_krs_tenders(krs, request_options=request_options))

    def get_companies_krs_by_krs_trademarks(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Trademarks owned or applied for by the company in the Polish Patent Office (UPRP): counts (total, active,
        pending), first and last application date and the list with number, name, type, status, dates, Nice classes and
        link. Same data as MCP ``get_company_trademarks``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trademarks (null when none are on record).

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_companies_krs_by_krs_trademarks(krs, request_options=request_options))

    def get_companies_krs_by_krs_transport_licenses(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """KREPTD register of road transport undertakings (GITD) — EU community licences (goods over / up to 3.5 t,
        passengers) and national road carrier permits with number, status (``valid``, ``suspended``, ``withdrawn``,
        ``revoked``, ``expired``, …), issue and expiry dates, issuing authority, vehicle counts, current certified
        copies (wypisy) and ``fleet_estimate`` (max of permit vehicles, licence vehicles and current certified copies).
        Keyed by NIP. Same data as MCP ``get_company_transport_licenses``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            KREPTD entry (``transport`` is null when the company holds no licence or permit).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_transport_licenses(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_waste_registry(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """BDO register (waste, products and packaging) — registration number, number of sites, activity flags and
        decisions with issue and validity dates. Keyed by NIP. Same data as MCP ``get_company_waste_registry``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            BDO entry (null when the company is not registered).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_waste_registry(krs, request_options=request_options)
        )

    def get_companies_krs_by_krs_website_facts(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Opening hours, branches, offer (CPV divisions and product/service names in PL/EN/DE), certifications, website
        technology and clients/partners linked from the site (matched to KRS companies), read from the company's own
        website. Same data as MCP ``get_company_website_facts``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Website facts (null when nothing has been read from the website).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_companies_krs_by_krs_website_facts(krs, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RegistersWithRawResponse:
        return self._with_raw_response


class AsyncRegisters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRegistersWithRawResponse(client, server, auth)

    async def get_ceidg_nip_by_nip_facilities(
        self, nip: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Pharmacies and pharmacy points from the Pharmacy Register (Centrum e-Zdrowia) and schools, kindergartens and
        other educational institutions from RSPO run by the company: counts, number of students, number of towns and the
        list of facilities with address and status. Same data as MCP ``get_company_facilities``. One request = one API
        call from the monthly quota.

        Args:
            nip: 10-digit NIP of a sole proprietorship (CEIDG).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Facilities (null when the company runs none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ceidg_nip_by_nip_facilities(nip, request_options=request_options)
        )

    async def get_ceidg_nip_by_nip_market_environment(
        self,
        nip: str,
        *,
        lang: LangVariantImzanoOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Same as ``/companies/krs/{krs}/market-environment`` for sole proprietors (CEIDG) with a public profile,
        matched by the main PKD class (PKD 2007 or PKD 2025). Indicators include the latest-month GUS retail price of
        what the industry sells (e.g. a men's haircut for hairdressers, a 5 km taxi ride for taxi drivers, bread for
        bakeries). Same data as MCP ``get_company_market_environment`` called with ``nip``. One request = one API call
        from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            lang: Language of summary, headlines and observations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market environment.

        Raises:
            ApiError: Missing, invalid, or revoked API key. No public sole-proprietor profile for this NIP or no
                statistics for its industry. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ceidg_nip_by_nip_market_environment(
                nip, lang=lang, request_options=request_options
            ),
        )

    async def get_ceidg_nip_by_nip_nfz_queues(
        self,
        nip: str,
        *,
        service: str | None = None,
        town: str | None = None,
        limit: int | None = 50,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """NFZ (National Health Fund) waiting lists of a healthcare provider by NIP (sole proprietors and any other
        provider) from the NFZ "Terminy leczenia" API: every NFZ-funded service it runs a waiting list for, per location
        — NFZ forecast waiting time (stable and urgent case), people waiting, average wait, address, phone, children,
        accessibility. Sorted by shortest wait. Refreshed twice a week. The forecast is not a booking. Same data as MCP
        ``get_company_nfz_queues``.

        Args:
            nip: Value sent with the request.
            service: Filter by a fragment of the service name (diacritics optional), e.g. ``okulist``, ``ortoped``,
                ``rezonans``.
            town: Filter by town or district, e.g. ``Poznań``.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NFZ waiting lists for the NIP.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ceidg_nip_by_nip_nfz_queues(
                nip, service=service, town=town, limit=limit, request_options=request_options
            ),
        )

    async def get_ceidg_nip_by_nip_procurement_counterparties(
        self, nip: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Buyers, contractors and consortium partners of a company or a sole proprietor (public CEIDG profile) by NIP,
        from BZP, TED and CRU. Same data as MCP ``get_company_procurement_counterparties``. One request = one API call
        from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparties.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ceidg_nip_by_nip_procurement_counterparties(
                nip, request_options=request_options
            ),
        )

    async def get_ceidg_nip_by_nip_transport_licenses(
        self, nip: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Same as ``/companies/krs/{krs}/transport-licenses`` for sole proprietors with a public profile (and any
        company) by NIP. Same data as MCP ``get_company_transport_licenses``. One request = one API call from the
        monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            KREPTD licences and permits; 404 when the NIP is not in KREPTD.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ceidg_nip_by_nip_transport_licenses(nip, request_options=request_options)
        )

    async def get_ceidg_nip_by_nip_website_facts(
        self, nip: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Same as ``/companies/krs/{krs}/website-facts`` for sole proprietors with a public profile (and any company)
        by NIP. Same data as MCP ``get_company_website_facts``. One request = one API call from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Website facts.

        Raises:
            ApiError: Resource not found. Missing, invalid, or revoked API key. Rate limit (120 requests per minute per
                key) or monthly quota exceeded. ``Retry-After`` says how many seconds to wait before retrying. ``error``
                is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ceidg_nip_by_nip_website_facts(nip, request_options=request_options)
        )

    async def get_companies_krs_by_krs_articles(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Full text of the company's latest articles of association or statute (umowa spółki / statut) from the KRS
        register files (RAR, Repozytorium Akt Rejestrowych), with document metadata. ``doc`` and ``text`` are null when
        the document is not available. Same data as MCP ``get_company_articles``. One request = one API call from the
        monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Latest articles of association / statute.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_articles(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_beneficiaries(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Beneficial owners of a KRS company from the Central Register of Beneficial Owners (CRBR) — name, nationality,
        country of residence and nature/extent of control. PESEL is never returned (birth year only). Sole proprietors
        are not in CRBR. Same data as MCP ``get_company_beneficiaries``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            CRBR filing with the list of beneficial owners.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_beneficiaries(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_corporate_tax(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Individual CIT data published by the Ministry of Finance for the largest taxpayers (revenue above EUR 50
        million) and tax capital groups: revenue, costs, income, loss, tax base and tax due per year (PLN with EUR/USD),
        effective rate and national rank by tax due. Revenue, costs and income are tax-return categories, not accounting
        figures, so they differ from the financial statement. Same data as MCP ``get_company_corporate_tax``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            CIT data (null when the company is not in the published lists).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_corporate_tax(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_court_gazette(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Notices about the company published in the Court and Commercial Gazette (Monitor Sądowy i Gospodarczy) —
        creditor calls, dissolution, mergers, liquidation, transformations — matched by KRS or NIP. Same data as MCP
        ``get_company_court_gazette``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            MSiG notices, newest first.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_court_gazette(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_energy_licenses(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Energy Regulatory Office (URE) concessions — electricity, gas, heat and liquid fuels — with validity dates
        and pending applications. Keyed by the company's NIP. Same data as MCP ``get_company_energy_licenses``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            URE concessions (null when the company holds none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_energy_licenses(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_eu_funds(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """EU cohesion-fund projects (Fundusze Europejskie, official MFiPR project lists) — programme, EU co-financing,
        total value and dates. Keyed by NIP. Not TED procurement, not FTS Commission grants, not SUDOP state aid. Same
        data as MCP ``get_company_eu_funds``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            European Funds projects of the company.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_eu_funds(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_eu_grants(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """European Commission Financial Transparency System awards — Horizon, LIFE, Erasmus+ and other direct/indirect
        management grants and contracts. Keyed by NIP (VAT). Same data as MCP ``get_company_procurement``. One request =
        one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            FTS awards of the company.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_eu_grants(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_facilities(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Pharmacies and pharmacy points from the Pharmacy Register (Centrum e-Zdrowia) and schools, kindergartens and
        other educational institutions from RSPO run by the company: counts, number of students, number of towns and the
        list of facilities with address and status. Same data as MCP ``get_company_facilities``. One request = one API
        call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Facilities (null when the company runs none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_facilities(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_filing_timeliness(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """For each recent financial year: period end, the date the annual financial statement was filed (KRS register
        entries and the Financial Document Repository), the statutory deadline (year end + 6 months + 15 days; +3 months
        for 2019–2020), days late or not filed, and whether a statutory auditor's report was filed. Also
        ``overdue_year`` when the latest statement is past its deadline and missing. Same data as MCP
        ``get_company_filing_timeliness``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Filing timeliness (null when the company has never filed a financial statement).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_filing_timeliness(
                krs, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_financial_licenses(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Polish Financial Supervision Authority (KNF) registers — licences and entries of banks, payment / e-money
        institutions, investment firms, insurers, lending institutions and agents, with KNF number, status,
        registration, decision and strike-off dates and services. Keyed by NIP. Same data as MCP
        ``get_company_financial_supervision``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            KNF entries (null when the company has none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_financial_licenses(
                krs, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_gpw(
        self,
        krs: str,
        *,
        include: str | None = None,
        series_limit: int | None = 250,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Listing snapshot for a KRS company matched to GPW Main Market, NewConnect, or GlobalConnect: ticker, ISIN,
        last close and change, market cap, shares, EPS, P/E, dividend and yield, plus a few recent daily bars. Quotes
        delayed ~15 minutes, in PLN.

        Not an official GPW licensed feed. ``gpw`` is ``null`` when the company is not listed / not matched.

        Optional history (still capped — never the full MAX chart):
        - ``include=series`` — daily OHLCV, default 250 bars, max 2000 (``series_limit``)
        - ``include=intraday`` — 1-minute bars for the last 10 calendar days
        - combine as ``include=series,intraday``

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            include: Comma-separated extras. Supported values ``series``, ``intraday``.
            series_limit: Daily bars when ``include`` contains ``series``. Ignored otherwise.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Listing snapshot (``gpw`` may be null).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_gpw(
                krs, include=include, series_limit=series_limit, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_insolvency(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Bankruptcy and restructuring proceedings from the National Debtor Register (Krajowy Rejestr Zadłużonych,
        KRZ): case numbers, court, proceeding type and status, key dates. Same data as MCP
        ``get_company_debt_registry``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            KRZ proceedings of the company.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_insolvency(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_market_environment(
        self,
        krs: str,
        *,
        lang: LangVariantImzanoOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Market environment of the company's industry, matched by its NAICS classification (else PKD 2007 class) and
        offer (CPV): a one-sentence ``summary`` with ``tone`` (favourable, unfavourable, mixed, stable) and up to 4
        strongest, non-overlapping ``indicators``. Each indicator has a ``headline``, a concrete ``observation`` with
        figures, ``impact`` on the company (positive, negative, neutral), ``source``, ``unit`` and the time ``series``.
        Indicators: revenue growth and median net margin of comparable companies computed from KRS financial statements
        (yearly), demand (sales or services volume, output), prices and bankruptcies from Monitly (Eurostat, GUS;
        monthly or quarterly), retail prices of what the company offers. Texts in ``lang`` (pl, en, de; default pl).
        ``market_environment`` is null when no statistics match the company's industry. Same data as MCP
        ``get_company_market_environment``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            lang: Language of summary, headlines and observations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market environment (null when no statistics match the company's industry).

        Raises:
            ApiError: Company not found. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_market_environment(
                krs, lang=lang, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_nfz_contracts(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """NFZ (National Health Fund) contracts of a healthcare provider — contract value per year since 2008, types of
        care with NFZ branch and the largest contracts (PLN). Keyed by the company's NIP. Same data as MCP
        ``get_company_nfz_contracts``.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NFZ contracts (``nfz`` is null when the company has no NFZ contracts).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_nfz_contracts(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_nfz_queues(
        self,
        krs: str,
        *,
        service: str | None = None,
        town: str | None = None,
        limit: int | None = 50,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """NFZ (National Health Fund) waiting lists of a healthcare provider from the NFZ "Terminy leczenia" API: every
        NFZ-funded service it runs a waiting list for, per location — NFZ forecast waiting time (stable and urgent
        case), people waiting, average wait, address, phone, children, accessibility. Sorted by shortest wait. Refreshed
        twice a week. The forecast is not a booking. Same data as MCP ``get_company_nfz_queues``.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            service: Filter by a fragment of the service name (diacritics optional), e.g. ``okulist``, ``ortoped``,
                ``rezonans``.
            town: Filter by town or district, e.g. ``Poznań``.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NFZ waiting lists (``queues`` is null when the provider has none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_nfz_queues(
                krs, service=service, town=town, limit=limit, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_procurement_counterparties(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Buyers the company most often wins public contracts from, contractors it most often awards contracts to, and
        consortium partners — from BZP, TED and CRU. Each with KRS (when known), number of contracts, total value
        (PLN/EUR/USD) and years; top 20 per role plus totals. Same data as MCP
        ``get_company_procurement_counterparties``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparties (null when the company has no public procurement).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_procurement_counterparties(
                krs, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_procurement_disputes(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """National Appeal Chamber (Krajowa Izba Odwoławcza, KIO) rulings in public procurement disputes involving the
        company: appeal counts by outcome (upheld, dismissed, discontinued, rejected), cases as participant or
        contracting authority, and the list of rulings with case number, date, role, outcome, counterparty, topic and
        link. Same data as MCP ``get_company_procurement_disputes``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            KIO rulings (null when none are on record).

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_procurement_disputes(
                krs, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_public_aid(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Public aid and de minimis aid from SUDOP (UOKiK) — full case list with amount, grantor, aid measure, purpose
        and date. Keyed by NIP. Same data as MCP ``get_company_public_aid``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Public aid cases of the company.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_public_aid(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_public_benefit(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Whether the organisation is on the NIW-CRSO list of public benefit organisations eligible for 1.5% of
        personal income tax, and the amounts transferred by tax offices per year with approximate number of donors,
        national and regional rank and year-on-year change. Same data as MCP ``get_company_public_benefit``. One request
        = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OPP data (null when the organisation is neither listed nor received transfers).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_public_benefit(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_public_contracts(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Contracts the company signed with public-sector bodies as contractor, from the Central Register of Contracts
        (CRU, Ministry of Finance): counts, total value in PLN/USD/EUR, number of buyers, top buyers and the list of
        contracts with date, subject (with EN/DE translation), value, buyer, status and link. Same data as MCP
        ``get_company_public_contracts``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Public contracts (null when none are on record).

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_public_contracts(
                krs, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_rail_punctuality(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Train punctuality of a passenger rail carrier from PKP PLK open rail data (last 30 days): runs, share on time
        (arrival at the final station under 6 minutes late, as in UTK statistics), average delay, cancellations,
        comparison with all carriers in Poland and rank, day-by-day series, punctuality by category/line, worst trains
        and runs, other carriers. ``rail_punctuality`` is null for companies that are not rail carriers. Same data as
        MCP ``get_company_rail_punctuality``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Train punctuality (null when the company is not a rail carrier).

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_rail_punctuality(
                krs, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_real_estate(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Company real estate from the latest financial statement (period ending 2025+): land incl. perpetual usufruct,
        buildings and premises, investment property (book values in PLN/EUR/USD), plus properties named as mortgage
        collateral (address, land-register KW numbers, creditor). Micro and small entities have no such breakdown. Same
        data as MCP ``get_company_real_estate``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Real estate (null when the balance sheet shows none).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_real_estate(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_sanctions(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsSanctionsResponse:
        """Sanctions and PEP screening for a KRS company.

        Entries with ``kind: entity`` (or no ``kind``) are the company itself on a sanctions list (MSWiA, EU, US, UK,
        World Bank), matched by KRS, NIP or REGON: the name on the list, listed and removed dates, restrictive measures
        and the legal grounds. Polish text stays in ``measures`` / ``justification``; English and German are in
        ``measures_i18n`` / ``justification_i18n``.

        Entries with ``kind: person`` are board members, proxies, owners and beneficial owners matched to sanctions
        lists (EU, UN, US, UK, MSWiA) or to PEP sources (Sejm, Wikidata, boards of companies majority-owned by the State
        Treasury): ``list_kind``, ``confidence``, the role in the company and public positions.

        ``sanctions`` is ``null`` when nothing matched.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sanctions and PEP payload. ``sanctions`` is null when nothing matched.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_sanctions(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_secured_liabilities(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Secured liabilities disclosed in the notes to the latest financial statement (period ending 2025+):
        mortgages, registered / financial pledges, transfers of ownership, assignments — with creditor, amount, secured
        debt, asset and land-register (KW) numbers. Same data as MCP ``get_company_secured_liabilities``. One request =
        one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Secured liabilities (null when nothing is disclosed).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_secured_liabilities(
                krs, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_tenders(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """Public procurement of one company: national tenders from the Public Procurement Bulletin (BZP) and
        EU-threshold tenders from TED — as contractor (awards won) and as contracting authority. Returns ``national``
        and ``eu`` blocks. Same data as MCP ``get_company_public_tenders / get_company_eu_tenders``. One request = one
        API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            ``national`` (BZP) and ``eu`` (TED) procurement of the company.

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_tenders(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_trademarks(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Trademarks owned or applied for by the company in the Polish Patent Office (UPRP): counts (total, active,
        pending), first and last application date and the list with number, name, type, status, dates, Nice classes and
        link. Same data as MCP ``get_company_trademarks``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trademarks (null when none are on record).

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_trademarks(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_transport_licenses(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """KREPTD register of road transport undertakings (GITD) — EU community licences (goods over / up to 3.5 t,
        passengers) and national road carrier permits with number, status (``valid``, ``suspended``, ``withdrawn``,
        ``revoked``, ``expired``, …), issue and expiry dates, issuing authority, vehicle counts, current certified
        copies (wypisy) and ``fleet_estimate`` (max of permit vehicles, licence vehicles and current certified copies).
        Keyed by NIP. Same data as MCP ``get_company_transport_licenses``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            KREPTD entry (``transport`` is null when the company holds no licence or permit).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_transport_licenses(
                krs, request_options=request_options
            ),
        )

    async def get_companies_krs_by_krs_waste_registry(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CompaniesKrsBeneficiariesResponse:
        """BDO register (waste, products and packaging) — registration number, number of sites, activity flags and
        decisions with issue and validity dates. Keyed by NIP. Same data as MCP ``get_company_waste_registry``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            BDO entry (null when the company is not registered).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_waste_registry(krs, request_options=request_options)
        )

    async def get_companies_krs_by_krs_website_facts(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Opening hours, branches, offer (CPV divisions and product/service names in PL/EN/DE), certifications, website
        technology and clients/partners linked from the site (matched to KRS companies), read from the company's own
        website. Same data as MCP ``get_company_website_facts``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Website facts (null when nothing has been read from the website).

        Raises:
            ApiError: Resource not found. Invalid request parameters. Missing, invalid, or revoked API key. Rate limit
                (120 requests per minute per key) or monthly quota exceeded. ``Retry-After`` says how many seconds to
                wait before retrying. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_companies_krs_by_krs_website_facts(krs, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRegistersWithRawResponse:
        return self._with_raw_response


class RegistersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_ceidg_nip_by_nip_facilities(
        self, nip: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipFacilitiesErrorBody]:
        """Pharmacies and pharmacy points from the Pharmacy Register (Centrum e-Zdrowia) and schools, kindergartens and
        other educational institutions from RSPO run by the company: counts, number of students, number of towns and the
        list of facilities with address and status. Same data as MCP ``get_company_facilities``. One request = one API
        call from the monthly quota.

        Args:
            nip: 10-digit NIP of a sole proprietorship (CEIDG).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/facilities"),
            path_params=[param[str]("nip", nip)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_facilities_error_mapper,
            request_options=request_options,
        )

    def get_ceidg_nip_by_nip_market_environment(
        self,
        nip: str,
        *,
        lang: LangVariantImzanoOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipMarketEnvironmentErrorBody]:
        """Same as ``/companies/krs/{krs}/market-environment`` for sole proprietors (CEIDG) with a public profile,
        matched by the main PKD class (PKD 2007 or PKD 2025). Indicators include the latest-month GUS retail price of
        what the industry sells (e.g. a men's haircut for hairdressers, a 5 km taxi ride for taxi drivers, bread for
        bakeries). Same data as MCP ``get_company_market_environment`` called with ``nip``. One request = one API call
        from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            lang: Language of summary, headlines and observations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/market-environment"),
            path_params=[param[str]("nip", nip)],
            query_params=[param[LangVariantImzanoOrStr | None]("lang", lang)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_market_environment_error_mapper,
            request_options=request_options,
        )

    def get_ceidg_nip_by_nip_nfz_queues(
        self,
        nip: str,
        *,
        service: str | None = None,
        town: str | None = None,
        limit: int | None = 50,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipNfzQueuesErrorBody]:
        """NFZ (National Health Fund) waiting lists of a healthcare provider by NIP (sole proprietors and any other
        provider) from the NFZ "Terminy leczenia" API: every NFZ-funded service it runs a waiting list for, per location
        — NFZ forecast waiting time (stable and urgent case), people waiting, average wait, address, phone, children,
        accessibility. Sorted by shortest wait. Refreshed twice a week. The forecast is not a booking. Same data as MCP
        ``get_company_nfz_queues``.

        Args:
            nip: Value sent with the request.
            service: Filter by a fragment of the service name (diacritics optional), e.g. ``okulist``, ``ortoped``,
                ``rezonans``.
            town: Filter by town or district, e.g. ``Poznań``.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/nfz-queues"),
            path_params=[param[str]("nip", nip)],
            query_params=[
                param[str | None]("service", service),
                param[str | None]("town", town),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_nfz_queues_error_mapper,
            request_options=request_options,
        )

    def get_ceidg_nip_by_nip_procurement_counterparties(
        self, nip: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipProcurementCounterpartiesErrorBody]:
        """Buyers, contractors and consortium partners of a company or a sole proprietor (public CEIDG profile) by NIP,
        from BZP, TED and CRU. Same data as MCP ``get_company_procurement_counterparties``. One request = one API call
        from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/procurement-counterparties"),
            path_params=[param[str]("nip", nip)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_procurement_counterparties_error_mapper,
            request_options=request_options,
        )

    def get_ceidg_nip_by_nip_transport_licenses(
        self, nip: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipTransportLicensesErrorBody]:
        """Same as ``/companies/krs/{krs}/transport-licenses`` for sole proprietors with a public profile (and any
        company) by NIP. Same data as MCP ``get_company_transport_licenses``. One request = one API call from the
        monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/transport-licenses"),
            path_params=[param[str]("nip", nip)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_transport_licenses_error_mapper,
            request_options=request_options,
        )

    def get_ceidg_nip_by_nip_website_facts(
        self, nip: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipWebsiteFactsErrorBody]:
        """Same as ``/companies/krs/{krs}/website-facts`` for sole proprietors with a public profile (and any company)
        by NIP. Same data as MCP ``get_company_website_facts``. One request = one API call from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/website-facts"),
            path_params=[param[str]("nip", nip)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_website_facts_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_articles(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Full text of the company's latest articles of association or statute (umowa spółki / statut) from the KRS
        register files (RAR, Repozytorium Akt Rejestrowych), with document metadata. ``doc`` and ``text`` are null when
        the document is not available. Same data as MCP ``get_company_articles``. One request = one API call from the
        monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/articles"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_beneficiaries(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsBeneficiariesErrorBody]:
        """Beneficial owners of a KRS company from the Central Register of Beneficial Owners (CRBR) — name, nationality,
        country of residence and nature/extent of control. PESEL is never returned (birth year only). Sole proprietors
        are not in CRBR. Same data as MCP ``get_company_beneficiaries``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/beneficiaries"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_beneficiaries_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_corporate_tax(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsCorporateTaxErrorBody]:
        """Individual CIT data published by the Ministry of Finance for the largest taxpayers (revenue above EUR 50
        million) and tax capital groups: revenue, costs, income, loss, tax base and tax due per year (PLN with EUR/USD),
        effective rate and national rank by tax due. Revenue, costs and income are tax-return categories, not accounting
        figures, so they differ from the financial statement. Same data as MCP ``get_company_corporate_tax``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/corporate-tax"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_corporate_tax_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_court_gazette(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsCourtGazetteErrorBody]:
        """Notices about the company published in the Court and Commercial Gazette (Monitor Sądowy i Gospodarczy) —
        creditor calls, dissolution, mergers, liquidation, transformations — matched by KRS or NIP. Same data as MCP
        ``get_company_court_gazette``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/court-gazette"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_court_gazette_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_energy_licenses(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsEnergyLicensesErrorBody]:
        """Energy Regulatory Office (URE) concessions — electricity, gas, heat and liquid fuels — with validity dates
        and pending applications. Keyed by the company's NIP. Same data as MCP ``get_company_energy_licenses``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/energy-licenses"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_energy_licenses_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_eu_funds(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsEuFundsErrorBody]:
        """EU cohesion-fund projects (Fundusze Europejskie, official MFiPR project lists) — programme, EU co-financing,
        total value and dates. Keyed by NIP. Not TED procurement, not FTS Commission grants, not SUDOP state aid. Same
        data as MCP ``get_company_eu_funds``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/eu-funds"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_eu_funds_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_eu_grants(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsEuGrantsErrorBody]:
        """European Commission Financial Transparency System awards — Horizon, LIFE, Erasmus+ and other direct/indirect
        management grants and contracts. Keyed by NIP (VAT). Same data as MCP ``get_company_procurement``. One request =
        one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/eu-grants"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_eu_grants_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_facilities(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsFacilitiesErrorBody]:
        """Pharmacies and pharmacy points from the Pharmacy Register (Centrum e-Zdrowia) and schools, kindergartens and
        other educational institutions from RSPO run by the company: counts, number of students, number of towns and the
        list of facilities with address and status. Same data as MCP ``get_company_facilities``. One request = one API
        call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/facilities"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_facilities_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_filing_timeliness(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsFilingTimelinessErrorBody]:
        """For each recent financial year: period end, the date the annual financial statement was filed (KRS register
        entries and the Financial Document Repository), the statutory deadline (year end + 6 months + 15 days; +3 months
        for 2019–2020), days late or not filed, and whether a statutory auditor's report was filed. Also
        ``overdue_year`` when the latest statement is past its deadline and missing. Same data as MCP
        ``get_company_filing_timeliness``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/filing-timeliness"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_filing_timeliness_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_financial_licenses(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsFinancialLicensesErrorBody]:
        """Polish Financial Supervision Authority (KNF) registers — licences and entries of banks, payment / e-money
        institutions, investment firms, insurers, lending institutions and agents, with KNF number, status,
        registration, decision and strike-off dates and services. Keyed by NIP. Same data as MCP
        ``get_company_financial_supervision``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/financial-licenses"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_financial_licenses_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_gpw(
        self,
        krs: str,
        *,
        include: str | None = None,
        series_limit: int | None = 250,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsGpwErrorBody]:
        """Listing snapshot for a KRS company matched to GPW Main Market, NewConnect, or GlobalConnect: ticker, ISIN,
        last close and change, market cap, shares, EPS, P/E, dividend and yield, plus a few recent daily bars. Quotes
        delayed ~15 minutes, in PLN.

        Not an official GPW licensed feed. ``gpw`` is ``null`` when the company is not listed / not matched.

        Optional history (still capped — never the full MAX chart):
        - ``include=series`` — daily OHLCV, default 250 bars, max 2000 (``series_limit``)
        - ``include=intraday`` — 1-minute bars for the last 10 calendar days
        - combine as ``include=series,intraday``

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            include: Comma-separated extras. Supported values ``series``, ``intraday``.
            series_limit: Daily bars when ``include`` contains ``series``. Ignored otherwise.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/gpw"),
            path_params=[param[str]("krs", krs)],
            query_params=[param[str | None]("include", include), param[int | None]("series_limit", series_limit)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_gpw_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_insolvency(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsInsolvencyErrorBody]:
        """Bankruptcy and restructuring proceedings from the National Debtor Register (Krajowy Rejestr Zadłużonych,
        KRZ): case numbers, court, proceeding type and status, key dates. Same data as MCP
        ``get_company_debt_registry``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/insolvency"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_insolvency_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_market_environment(
        self,
        krs: str,
        *,
        lang: LangVariantImzanoOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsMarketEnvironmentErrorBody]:
        """Market environment of the company's industry, matched by its NAICS classification (else PKD 2007 class) and
        offer (CPV): a one-sentence ``summary`` with ``tone`` (favourable, unfavourable, mixed, stable) and up to 4
        strongest, non-overlapping ``indicators``. Each indicator has a ``headline``, a concrete ``observation`` with
        figures, ``impact`` on the company (positive, negative, neutral), ``source``, ``unit`` and the time ``series``.
        Indicators: revenue growth and median net margin of comparable companies computed from KRS financial statements
        (yearly), demand (sales or services volume, output), prices and bankruptcies from Monitly (Eurostat, GUS;
        monthly or quarterly), retail prices of what the company offers. Texts in ``lang`` (pl, en, de; default pl).
        ``market_environment`` is null when no statistics match the company's industry. Same data as MCP
        ``get_company_market_environment``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            lang: Language of summary, headlines and observations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/market-environment"),
            path_params=[param[str]("krs", krs)],
            query_params=[param[LangVariantImzanoOrStr | None]("lang", lang)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_market_environment_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_nfz_contracts(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsNfzContractsErrorBody]:
        """NFZ (National Health Fund) contracts of a healthcare provider — contract value per year since 2008, types of
        care with NFZ branch and the largest contracts (PLN). Keyed by the company's NIP. Same data as MCP
        ``get_company_nfz_contracts``.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/nfz-contracts"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_nfz_contracts_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_nfz_queues(
        self,
        krs: str,
        *,
        service: str | None = None,
        town: str | None = None,
        limit: int | None = 50,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsNfzQueuesErrorBody]:
        """NFZ (National Health Fund) waiting lists of a healthcare provider from the NFZ "Terminy leczenia" API: every
        NFZ-funded service it runs a waiting list for, per location — NFZ forecast waiting time (stable and urgent
        case), people waiting, average wait, address, phone, children, accessibility. Sorted by shortest wait. Refreshed
        twice a week. The forecast is not a booking. Same data as MCP ``get_company_nfz_queues``.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            service: Filter by a fragment of the service name (diacritics optional), e.g. ``okulist``, ``ortoped``,
                ``rezonans``.
            town: Filter by town or district, e.g. ``Poznań``.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/nfz-queues"),
            path_params=[param[str]("krs", krs)],
            query_params=[
                param[str | None]("service", service),
                param[str | None]("town", town),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_nfz_queues_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_procurement_counterparties(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsProcurementCounterpartiesErrorBody]:
        """Buyers the company most often wins public contracts from, contractors it most often awards contracts to, and
        consortium partners — from BZP, TED and CRU. Each with KRS (when known), number of contracts, total value
        (PLN/EUR/USD) and years; top 20 per role plus totals. Same data as MCP
        ``get_company_procurement_counterparties``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/procurement-counterparties"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_procurement_counterparties_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_procurement_disputes(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """National Appeal Chamber (Krajowa Izba Odwoławcza, KIO) rulings in public procurement disputes involving the
        company: appeal counts by outcome (upheld, dismissed, discontinued, rejected), cases as participant or
        contracting authority, and the list of rulings with case number, date, role, outcome, counterparty, topic and
        link. Same data as MCP ``get_company_procurement_disputes``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/procurement-disputes"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_public_aid(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsPublicAidErrorBody]:
        """Public aid and de minimis aid from SUDOP (UOKiK) — full case list with amount, grantor, aid measure, purpose
        and date. Keyed by NIP. Same data as MCP ``get_company_public_aid``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/public-aid"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_public_aid_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_public_benefit(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsPublicBenefitErrorBody]:
        """Whether the organisation is on the NIW-CRSO list of public benefit organisations eligible for 1.5% of
        personal income tax, and the amounts transferred by tax offices per year with approximate number of donors,
        national and regional rank and year-on-year change. Same data as MCP ``get_company_public_benefit``. One request
        = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/public-benefit"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_public_benefit_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_public_contracts(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Contracts the company signed with public-sector bodies as contractor, from the Central Register of Contracts
        (CRU, Ministry of Finance): counts, total value in PLN/USD/EUR, number of buyers, top buyers and the list of
        contracts with date, subject (with EN/DE translation), value, buyer, status and link. Same data as MCP
        ``get_company_public_contracts``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/public-contracts"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_rail_punctuality(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Train punctuality of a passenger rail carrier from PKP PLK open rail data (last 30 days): runs, share on time
        (arrival at the final station under 6 minutes late, as in UTK statistics), average delay, cancellations,
        comparison with all carriers in Poland and rank, day-by-day series, punctuality by category/line, worst trains
        and runs, other carriers. ``rail_punctuality`` is null for companies that are not rail carriers. Same data as
        MCP ``get_company_rail_punctuality``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/rail-punctuality"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_real_estate(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsRealEstateErrorBody]:
        """Company real estate from the latest financial statement (period ending 2025+): land incl. perpetual usufruct,
        buildings and premises, investment property (book values in PLN/EUR/USD), plus properties named as mortgage
        collateral (address, land-register KW numbers, creditor). Micro and small entities have no such breakdown. Same
        data as MCP ``get_company_real_estate``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/real-estate"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_real_estate_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_sanctions(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsSanctionsResponse, GetCompaniesKrsByKrsSanctionsErrorBody]:
        """Sanctions and PEP screening for a KRS company.

        Entries with ``kind: entity`` (or no ``kind``) are the company itself on a sanctions list (MSWiA, EU, US, UK,
        World Bank), matched by KRS, NIP or REGON: the name on the list, listed and removed dates, restrictive measures
        and the legal grounds. Polish text stays in ``measures`` / ``justification``; English and German are in
        ``measures_i18n`` / ``justification_i18n``.

        Entries with ``kind: person`` are board members, proxies, owners and beneficial owners matched to sanctions
        lists (EU, UN, US, UK, MSWiA) or to PEP sources (Sejm, Wikidata, boards of companies majority-owned by the State
        Treasury): ``list_kind``, ``confidence``, the role in the company and public positions.

        ``sanctions`` is ``null`` when nothing matched.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/sanctions"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsSanctionsResponse],
            error_mapper=get_companies_krs_by_krs_sanctions_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_secured_liabilities(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsSecuredLiabilitiesErrorBody]:
        """Secured liabilities disclosed in the notes to the latest financial statement (period ending 2025+):
        mortgages, registered / financial pledges, transfers of ownership, assignments — with creditor, amount, secured
        debt, asset and land-register (KW) numbers. Same data as MCP ``get_company_secured_liabilities``. One request =
        one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/secured-liabilities"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_secured_liabilities_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_tenders(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsTendersErrorBody]:
        """Public procurement of one company: national tenders from the Public Procurement Bulletin (BZP) and
        EU-threshold tenders from TED — as contractor (awards won) and as contracting authority. Returns ``national``
        and ``eu`` blocks. Same data as MCP ``get_company_public_tenders / get_company_eu_tenders``. One request = one
        API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/tenders"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_tenders_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_trademarks(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Trademarks owned or applied for by the company in the Polish Patent Office (UPRP): counts (total, active,
        pending), first and last application date and the list with number, name, type, status, dates, Nice classes and
        link. Same data as MCP ``get_company_trademarks``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/trademarks"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_transport_licenses(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsTransportLicensesErrorBody]:
        """KREPTD register of road transport undertakings (GITD) — EU community licences (goods over / up to 3.5 t,
        passengers) and national road carrier permits with number, status (``valid``, ``suspended``, ``withdrawn``,
        ``revoked``, ``expired``, …), issue and expiry dates, issuing authority, vehicle counts, current certified
        copies (wypisy) and ``fleet_estimate`` (max of permit vehicles, licence vehicles and current certified copies).
        Keyed by NIP. Same data as MCP ``get_company_transport_licenses``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/transport-licenses"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_transport_licenses_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_waste_registry(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsWasteRegistryErrorBody]:
        """BDO register (waste, products and packaging) — registration number, number of sites, activity flags and
        decisions with issue and validity dates. Keyed by NIP. Same data as MCP ``get_company_waste_registry``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/waste-registry"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_waste_registry_error_mapper,
            request_options=request_options,
        )

    def get_companies_krs_by_krs_website_facts(
        self, krs: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsWebsiteFactsErrorBody]:
        """Opening hours, branches, offer (CPV divisions and product/service names in PL/EN/DE), certifications, website
        technology and clients/partners linked from the site (matched to KRS companies), read from the company's own
        website. Same data as MCP ``get_company_website_facts``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/website-facts"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_website_facts_error_mapper,
            request_options=request_options,
        )


class AsyncRegistersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_ceidg_nip_by_nip_facilities(
        self, nip: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipFacilitiesErrorBody]:
        """Pharmacies and pharmacy points from the Pharmacy Register (Centrum e-Zdrowia) and schools, kindergartens and
        other educational institutions from RSPO run by the company: counts, number of students, number of towns and the
        list of facilities with address and status. Same data as MCP ``get_company_facilities``. One request = one API
        call from the monthly quota.

        Args:
            nip: 10-digit NIP of a sole proprietorship (CEIDG).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/facilities"),
            path_params=[param[str]("nip", nip)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_facilities_error_mapper,
            request_options=request_options,
        )

    async def get_ceidg_nip_by_nip_market_environment(
        self,
        nip: str,
        *,
        lang: LangVariantImzanoOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipMarketEnvironmentErrorBody]:
        """Same as ``/companies/krs/{krs}/market-environment`` for sole proprietors (CEIDG) with a public profile,
        matched by the main PKD class (PKD 2007 or PKD 2025). Indicators include the latest-month GUS retail price of
        what the industry sells (e.g. a men's haircut for hairdressers, a 5 km taxi ride for taxi drivers, bread for
        bakeries). Same data as MCP ``get_company_market_environment`` called with ``nip``. One request = one API call
        from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            lang: Language of summary, headlines and observations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/market-environment"),
            path_params=[param[str]("nip", nip)],
            query_params=[param[LangVariantImzanoOrStr | None]("lang", lang)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_market_environment_error_mapper,
            request_options=request_options,
        )

    async def get_ceidg_nip_by_nip_nfz_queues(
        self,
        nip: str,
        *,
        service: str | None = None,
        town: str | None = None,
        limit: int | None = 50,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipNfzQueuesErrorBody]:
        """NFZ (National Health Fund) waiting lists of a healthcare provider by NIP (sole proprietors and any other
        provider) from the NFZ "Terminy leczenia" API: every NFZ-funded service it runs a waiting list for, per location
        — NFZ forecast waiting time (stable and urgent case), people waiting, average wait, address, phone, children,
        accessibility. Sorted by shortest wait. Refreshed twice a week. The forecast is not a booking. Same data as MCP
        ``get_company_nfz_queues``.

        Args:
            nip: Value sent with the request.
            service: Filter by a fragment of the service name (diacritics optional), e.g. ``okulist``, ``ortoped``,
                ``rezonans``.
            town: Filter by town or district, e.g. ``Poznań``.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/nfz-queues"),
            path_params=[param[str]("nip", nip)],
            query_params=[
                param[str | None]("service", service),
                param[str | None]("town", town),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_nfz_queues_error_mapper,
            request_options=request_options,
        )

    async def get_ceidg_nip_by_nip_procurement_counterparties(
        self, nip: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipProcurementCounterpartiesErrorBody]:
        """Buyers, contractors and consortium partners of a company or a sole proprietor (public CEIDG profile) by NIP,
        from BZP, TED and CRU. Same data as MCP ``get_company_procurement_counterparties``. One request = one API call
        from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/procurement-counterparties"),
            path_params=[param[str]("nip", nip)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_procurement_counterparties_error_mapper,
            request_options=request_options,
        )

    async def get_ceidg_nip_by_nip_transport_licenses(
        self, nip: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipTransportLicensesErrorBody]:
        """Same as ``/companies/krs/{krs}/transport-licenses`` for sole proprietors with a public profile (and any
        company) by NIP. Same data as MCP ``get_company_transport_licenses``. One request = one API call from the
        monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/transport-licenses"),
            path_params=[param[str]("nip", nip)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_transport_licenses_error_mapper,
            request_options=request_options,
        )

    async def get_ceidg_nip_by_nip_website_facts(
        self, nip: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCeidgNipByNipWebsiteFactsErrorBody]:
        """Same as ``/companies/krs/{krs}/website-facts`` for sole proprietors with a public profile (and any company)
        by NIP. Same data as MCP ``get_company_website_facts``. One request = one API call from the monthly quota.

        Args:
            nip: 10-digit NIP (non-digits are stripped).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ceidg/nip/{nip}/website-facts"),
            path_params=[param[str]("nip", nip)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_ceidg_nip_by_nip_website_facts_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_articles(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Full text of the company's latest articles of association or statute (umowa spółki / statut) from the KRS
        register files (RAR, Repozytorium Akt Rejestrowych), with document metadata. ``doc`` and ``text`` are null when
        the document is not available. Same data as MCP ``get_company_articles``. One request = one API call from the
        monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/articles"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_beneficiaries(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsBeneficiariesErrorBody]:
        """Beneficial owners of a KRS company from the Central Register of Beneficial Owners (CRBR) — name, nationality,
        country of residence and nature/extent of control. PESEL is never returned (birth year only). Sole proprietors
        are not in CRBR. Same data as MCP ``get_company_beneficiaries``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/beneficiaries"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_beneficiaries_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_corporate_tax(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsCorporateTaxErrorBody]:
        """Individual CIT data published by the Ministry of Finance for the largest taxpayers (revenue above EUR 50
        million) and tax capital groups: revenue, costs, income, loss, tax base and tax due per year (PLN with EUR/USD),
        effective rate and national rank by tax due. Revenue, costs and income are tax-return categories, not accounting
        figures, so they differ from the financial statement. Same data as MCP ``get_company_corporate_tax``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/corporate-tax"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_corporate_tax_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_court_gazette(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsCourtGazetteErrorBody]:
        """Notices about the company published in the Court and Commercial Gazette (Monitor Sądowy i Gospodarczy) —
        creditor calls, dissolution, mergers, liquidation, transformations — matched by KRS or NIP. Same data as MCP
        ``get_company_court_gazette``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/court-gazette"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_court_gazette_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_energy_licenses(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsEnergyLicensesErrorBody]:
        """Energy Regulatory Office (URE) concessions — electricity, gas, heat and liquid fuels — with validity dates
        and pending applications. Keyed by the company's NIP. Same data as MCP ``get_company_energy_licenses``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/energy-licenses"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_energy_licenses_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_eu_funds(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsEuFundsErrorBody]:
        """EU cohesion-fund projects (Fundusze Europejskie, official MFiPR project lists) — programme, EU co-financing,
        total value and dates. Keyed by NIP. Not TED procurement, not FTS Commission grants, not SUDOP state aid. Same
        data as MCP ``get_company_eu_funds``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/eu-funds"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_eu_funds_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_eu_grants(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsEuGrantsErrorBody]:
        """European Commission Financial Transparency System awards — Horizon, LIFE, Erasmus+ and other direct/indirect
        management grants and contracts. Keyed by NIP (VAT). Same data as MCP ``get_company_procurement``. One request =
        one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/eu-grants"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_eu_grants_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_facilities(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsFacilitiesErrorBody]:
        """Pharmacies and pharmacy points from the Pharmacy Register (Centrum e-Zdrowia) and schools, kindergartens and
        other educational institutions from RSPO run by the company: counts, number of students, number of towns and the
        list of facilities with address and status. Same data as MCP ``get_company_facilities``. One request = one API
        call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/facilities"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_facilities_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_filing_timeliness(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsFilingTimelinessErrorBody]:
        """For each recent financial year: period end, the date the annual financial statement was filed (KRS register
        entries and the Financial Document Repository), the statutory deadline (year end + 6 months + 15 days; +3 months
        for 2019–2020), days late or not filed, and whether a statutory auditor's report was filed. Also
        ``overdue_year`` when the latest statement is past its deadline and missing. Same data as MCP
        ``get_company_filing_timeliness``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/filing-timeliness"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_filing_timeliness_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_financial_licenses(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsFinancialLicensesErrorBody]:
        """Polish Financial Supervision Authority (KNF) registers — licences and entries of banks, payment / e-money
        institutions, investment firms, insurers, lending institutions and agents, with KNF number, status,
        registration, decision and strike-off dates and services. Keyed by NIP. Same data as MCP
        ``get_company_financial_supervision``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/financial-licenses"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_financial_licenses_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_gpw(
        self,
        krs: str,
        *,
        include: str | None = None,
        series_limit: int | None = 250,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsGpwErrorBody]:
        """Listing snapshot for a KRS company matched to GPW Main Market, NewConnect, or GlobalConnect: ticker, ISIN,
        last close and change, market cap, shares, EPS, P/E, dividend and yield, plus a few recent daily bars. Quotes
        delayed ~15 minutes, in PLN.

        Not an official GPW licensed feed. ``gpw`` is ``null`` when the company is not listed / not matched.

        Optional history (still capped — never the full MAX chart):
        - ``include=series`` — daily OHLCV, default 250 bars, max 2000 (``series_limit``)
        - ``include=intraday`` — 1-minute bars for the last 10 calendar days
        - combine as ``include=series,intraday``

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            include: Comma-separated extras. Supported values ``series``, ``intraday``.
            series_limit: Daily bars when ``include`` contains ``series``. Ignored otherwise.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/gpw"),
            path_params=[param[str]("krs", krs)],
            query_params=[param[str | None]("include", include), param[int | None]("series_limit", series_limit)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_gpw_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_insolvency(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsInsolvencyErrorBody]:
        """Bankruptcy and restructuring proceedings from the National Debtor Register (Krajowy Rejestr Zadłużonych,
        KRZ): case numbers, court, proceeding type and status, key dates. Same data as MCP
        ``get_company_debt_registry``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/insolvency"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_insolvency_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_market_environment(
        self,
        krs: str,
        *,
        lang: LangVariantImzanoOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsMarketEnvironmentErrorBody]:
        """Market environment of the company's industry, matched by its NAICS classification (else PKD 2007 class) and
        offer (CPV): a one-sentence ``summary`` with ``tone`` (favourable, unfavourable, mixed, stable) and up to 4
        strongest, non-overlapping ``indicators``. Each indicator has a ``headline``, a concrete ``observation`` with
        figures, ``impact`` on the company (positive, negative, neutral), ``source``, ``unit`` and the time ``series``.
        Indicators: revenue growth and median net margin of comparable companies computed from KRS financial statements
        (yearly), demand (sales or services volume, output), prices and bankruptcies from Monitly (Eurostat, GUS;
        monthly or quarterly), retail prices of what the company offers. Texts in ``lang`` (pl, en, de; default pl).
        ``market_environment`` is null when no statistics match the company's industry. Same data as MCP
        ``get_company_market_environment``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            lang: Language of summary, headlines and observations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/market-environment"),
            path_params=[param[str]("krs", krs)],
            query_params=[param[LangVariantImzanoOrStr | None]("lang", lang)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_market_environment_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_nfz_contracts(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsNfzContractsErrorBody]:
        """NFZ (National Health Fund) contracts of a healthcare provider — contract value per year since 2008, types of
        care with NFZ branch and the largest contracts (PLN). Keyed by the company's NIP. Same data as MCP
        ``get_company_nfz_contracts``.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/nfz-contracts"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_nfz_contracts_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_nfz_queues(
        self,
        krs: str,
        *,
        service: str | None = None,
        town: str | None = None,
        limit: int | None = 50,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsNfzQueuesErrorBody]:
        """NFZ (National Health Fund) waiting lists of a healthcare provider from the NFZ "Terminy leczenia" API: every
        NFZ-funded service it runs a waiting list for, per location — NFZ forecast waiting time (stable and urgent
        case), people waiting, average wait, address, phone, children, accessibility. Sorted by shortest wait. Refreshed
        twice a week. The forecast is not a booking. Same data as MCP ``get_company_nfz_queues``.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            service: Filter by a fragment of the service name (diacritics optional), e.g. ``okulist``, ``ortoped``,
                ``rezonans``.
            town: Filter by town or district, e.g. ``Poznań``.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/nfz-queues"),
            path_params=[param[str]("krs", krs)],
            query_params=[
                param[str | None]("service", service),
                param[str | None]("town", town),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_nfz_queues_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_procurement_counterparties(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsProcurementCounterpartiesErrorBody]:
        """Buyers the company most often wins public contracts from, contractors it most often awards contracts to, and
        consortium partners — from BZP, TED and CRU. Each with KRS (when known), number of contracts, total value
        (PLN/EUR/USD) and years; top 20 per role plus totals. Same data as MCP
        ``get_company_procurement_counterparties``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/procurement-counterparties"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_procurement_counterparties_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_procurement_disputes(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """National Appeal Chamber (Krajowa Izba Odwoławcza, KIO) rulings in public procurement disputes involving the
        company: appeal counts by outcome (upheld, dismissed, discontinued, rejected), cases as participant or
        contracting authority, and the list of rulings with case number, date, role, outcome, counterparty, topic and
        link. Same data as MCP ``get_company_procurement_disputes``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/procurement-disputes"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_public_aid(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsPublicAidErrorBody]:
        """Public aid and de minimis aid from SUDOP (UOKiK) — full case list with amount, grantor, aid measure, purpose
        and date. Keyed by NIP. Same data as MCP ``get_company_public_aid``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/public-aid"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_public_aid_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_public_benefit(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsPublicBenefitErrorBody]:
        """Whether the organisation is on the NIW-CRSO list of public benefit organisations eligible for 1.5% of
        personal income tax, and the amounts transferred by tax offices per year with approximate number of donors,
        national and regional rank and year-on-year change. Same data as MCP ``get_company_public_benefit``. One request
        = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/public-benefit"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_public_benefit_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_public_contracts(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Contracts the company signed with public-sector bodies as contractor, from the Central Register of Contracts
        (CRU, Ministry of Finance): counts, total value in PLN/USD/EUR, number of buyers, top buyers and the list of
        contracts with date, subject (with EN/DE translation), value, buyer, status and link. Same data as MCP
        ``get_company_public_contracts``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/public-contracts"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_rail_punctuality(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Train punctuality of a passenger rail carrier from PKP PLK open rail data (last 30 days): runs, share on time
        (arrival at the final station under 6 minutes late, as in UTK statistics), average delay, cancellations,
        comparison with all carriers in Poland and rank, day-by-day series, punctuality by category/line, worst trains
        and runs, other carriers. ``rail_punctuality`` is null for companies that are not rail carriers. Same data as
        MCP ``get_company_rail_punctuality``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/rail-punctuality"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_real_estate(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsRealEstateErrorBody]:
        """Company real estate from the latest financial statement (period ending 2025+): land incl. perpetual usufruct,
        buildings and premises, investment property (book values in PLN/EUR/USD), plus properties named as mortgage
        collateral (address, land-register KW numbers, creditor). Micro and small entities have no such breakdown. Same
        data as MCP ``get_company_real_estate``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/real-estate"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_real_estate_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_sanctions(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsSanctionsResponse, GetCompaniesKrsByKrsSanctionsErrorBody]:
        """Sanctions and PEP screening for a KRS company.

        Entries with ``kind: entity`` (or no ``kind``) are the company itself on a sanctions list (MSWiA, EU, US, UK,
        World Bank), matched by KRS, NIP or REGON: the name on the list, listed and removed dates, restrictive measures
        and the legal grounds. Polish text stays in ``measures`` / ``justification``; English and German are in
        ``measures_i18n`` / ``justification_i18n``.

        Entries with ``kind: person`` are board members, proxies, owners and beneficial owners matched to sanctions
        lists (EU, UN, US, UK, MSWiA) or to PEP sources (Sejm, Wikidata, boards of companies majority-owned by the State
        Treasury): ``list_kind``, ``confidence``, the role in the company and public positions.

        ``sanctions`` is ``null`` when nothing matched.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/sanctions"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsSanctionsResponse],
            error_mapper=get_companies_krs_by_krs_sanctions_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_secured_liabilities(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsSecuredLiabilitiesErrorBody]:
        """Secured liabilities disclosed in the notes to the latest financial statement (period ending 2025+):
        mortgages, registered / financial pledges, transfers of ownership, assignments — with creditor, amount, secured
        debt, asset and land-register (KW) numbers. Same data as MCP ``get_company_secured_liabilities``. One request =
        one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/secured-liabilities"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_secured_liabilities_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_tenders(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsTendersErrorBody]:
        """Public procurement of one company: national tenders from the Public Procurement Bulletin (BZP) and
        EU-threshold tenders from TED — as contractor (awards won) and as contracting authority. Returns ``national``
        and ``eu`` blocks. Same data as MCP ``get_company_public_tenders / get_company_eu_tenders``. One request = one
        API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/tenders"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_tenders_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_trademarks(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Trademarks owned or applied for by the company in the Polish Patent Office (UPRP): counts (total, active,
        pending), first and last application date and the list with number, name, type, status, dates, Nice classes and
        link. Same data as MCP ``get_company_trademarks``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/trademarks"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_transport_licenses(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsTransportLicensesErrorBody]:
        """KREPTD register of road transport undertakings (GITD) — EU community licences (goods over / up to 3.5 t,
        passengers) and national road carrier permits with number, status (``valid``, ``suspended``, ``withdrawn``,
        ``revoked``, ``expired``, …), issue and expiry dates, issuing authority, vehicle counts, current certified
        copies (wypisy) and ``fleet_estimate`` (max of permit vehicles, licence vehicles and current certified copies).
        Keyed by NIP. Same data as MCP ``get_company_transport_licenses``. One request = one API call from the monthly
        quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/transport-licenses"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_transport_licenses_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_waste_registry(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CompaniesKrsBeneficiariesResponse, GetCompaniesKrsByKrsWasteRegistryErrorBody]:
        """BDO register (waste, products and packaging) — registration number, number of sites, activity flags and
        decisions with issue and validity dates. Keyed by NIP. Same data as MCP ``get_company_waste_registry``. One
        request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/waste-registry"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CompaniesKrsBeneficiariesResponse],
            error_mapper=get_companies_krs_by_krs_waste_registry_error_mapper,
            request_options=request_options,
        )

    async def get_companies_krs_by_krs_website_facts(
        self, krs: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetCompaniesKrsByKrsWebsiteFactsErrorBody]:
        """Opening hours, branches, offer (CPV divisions and product/service names in PL/EN/DE), certifications, website
        technology and clients/partners linked from the site (matched to KRS companies), read from the company's own
        website. Same data as MCP ``get_company_website_facts``. One request = one API call from the monthly quota.

        Args:
            krs: KRS input is normalized by stripping non-digits and left-padding to 10 digits.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/companies/krs/{krs}/website-facts"),
            path_params=[param[str]("krs", krs)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_companies_krs_by_krs_website_facts_error_mapper,
            request_options=request_options,
        )
