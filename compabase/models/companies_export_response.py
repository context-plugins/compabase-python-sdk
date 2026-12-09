from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .company_list_item import CompanyListItem, CompanyListItemDict
from .company_list_pagination import CompanyListPagination, CompanyListPaginationDict


class CompaniesExportResponse(SdkBaseModel):
    data: list[CompanyListItem]
    """One page of result rows (same filters as the request); length ≤ ``pagination.limit``."""

    pagination: CompanyListPagination


class CompaniesExportResponseDict(TypedDict):
    data: list[CompanyListItemDict]
    pagination: CompanyListPaginationDict
