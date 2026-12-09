from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_variant_zsmzsg import DataVariantZsmzsg, DataVariantZsmzsgDict


class ErrorResponseError(SdkBaseModel):
    status_code: int = Field(alias="statusCode")
    """HTTP status code."""

    status_message: str = Field(alias="statusMessage")
    """HTTP status text."""

    message: str
    """Short error summary (same as statusMessage for most errors)."""

    data: Optional[DataVariantZsmzsg] = UNSET


class ErrorResponseErrorDict(TypedDict):
    status_code: int
    status_message: str
    message: str
    data: NotRequired[DataVariantZsmzsgDict]
