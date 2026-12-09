from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetCeidgNipByNipMarketEnvironmentErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetCeidgNipByNipMarketEnvironmentError:
    def map(self, status_code: int, content: bytes) -> GetCeidgNipByNipMarketEnvironmentErrorBody:
        match status_code:
            case 401:
                return decode_json[ErrorResponse](content)
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_ceidg_nip_by_nip_market_environment_error_mapper: Final[
    ErrorMapper[GetCeidgNipByNipMarketEnvironmentErrorBody]
] = _GetCeidgNipByNipMarketEnvironmentError()
