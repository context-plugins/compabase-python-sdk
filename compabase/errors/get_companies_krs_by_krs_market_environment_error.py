from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCompaniesKrsByKrsMarketEnvironmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCompaniesKrsByKrsMarketEnvironmentError:
    def map(self, status_code: int, content: bytes) -> GetCompaniesKrsByKrsMarketEnvironmentErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_companies_krs_by_krs_market_environment_error_mapper: Final[
    ErrorMapper[GetCompaniesKrsByKrsMarketEnvironmentErrorBody]
] = _GetCompaniesKrsByKrsMarketEnvironmentError()
