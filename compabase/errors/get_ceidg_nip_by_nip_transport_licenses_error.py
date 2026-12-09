from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetCeidgNipByNipTransportLicensesErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetCeidgNipByNipTransportLicensesError:
    def map(self, status_code: int, content: bytes) -> GetCeidgNipByNipTransportLicensesErrorBody:
        match status_code:
            case 400 | 401 | 404 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_ceidg_nip_by_nip_transport_licenses_error_mapper: Final[
    ErrorMapper[GetCeidgNipByNipTransportLicensesErrorBody]
] = _GetCeidgNipByNipTransportLicensesError()
