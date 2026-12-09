from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_data import ErrorData, ErrorDataDict


class DataVariantZsmzsg(SdkBaseModel):
    message: Optional[str] = UNSET
    """Human-readable message (used by 401 responses)."""

    error: Optional[ErrorData] = UNSET


class DataVariantZsmzsgDict(TypedDict):
    message: NotRequired[str]
    error: NotRequired[ErrorDataDict]
