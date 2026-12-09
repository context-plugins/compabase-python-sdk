from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortGetCompanies(str, Enum):
    """Sort the result set by one column (default: completeness / revenue ranking). Rows without a value in that column
    are excluded while sorting. Text columns (``name``, ``nip``, ``regon``, ``city``, ``region``, ``postal_code``) sort
    alphabetically; ``registration_date`` with ``dir=desc`` lists the newest registrations first (future-dated register
    errors are skipped); ``revenue_growth`` with ``dir=desc`` lists the fastest-growing companies (y/y revenue growth in
    %, latest vs previous financial year from KRS statements; combine with ``revenue_min`` to skip small companies). Not
    applied to free-text (``q``) or ``keywords`` searches, which keep relevance order."""

    REVENUE = "revenue"
    PROFIT_NET = "profit_net"
    ESTIMATED_VALUE = "estimated_value"
    TOTAL_ASSETS = "total_assets"
    OPERATING_COSTS_TOTAL = "operating_costs_total"
    FIXED_ASSETS = "fixed_assets"
    CURRENT_ASSETS = "current_assets"
    EQUITY = "equity"
    LIABILITIES_AND_PROVISIONS = "liabilities_and_provisions"
    CAPITAL = "capital"
    REGISTRATION_DATE = "registration_date"
    REVENUE_GROWTH = "revenue_growth"
    NAME = "name"
    NIP = "nip"
    REGON = "regon"
    CITY = "city"
    REGION = "region"
    POSTAL_CODE = "postal_code"

    __str__ = str.__str__


SortGetCompaniesOrStr: TypeAlias = Annotated[SortGetCompanies | str, open_enum_validator(SortGetCompanies)]
