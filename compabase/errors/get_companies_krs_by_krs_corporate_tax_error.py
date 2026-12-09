from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetCompaniesKrsByKrsCorporateTaxErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetCompaniesKrsByKrsCorporateTaxError:
    def map(self, status_code: int, content: bytes) -> GetCompaniesKrsByKrsCorporateTaxErrorBody:
        match status_code:
            case 400 | 401 | 404 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_companies_krs_by_krs_corporate_tax_error_mapper: Final[
    ErrorMapper[GetCompaniesKrsByKrsCorporateTaxErrorBody]
] = _GetCompaniesKrsByKrsCorporateTaxError()
