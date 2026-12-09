from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_data import ErrorData, ErrorDataDict


class Data(SdkBaseModel):
    """Domain error payload set by the handler."""

    message: Optional[str] = UNSET
    """Human-readable message (used by 401 responses)."""

    error: Optional[ErrorData] = UNSET


class DataDict(TypedDict):
    message: NotRequired[str]
    error: NotRequired[ErrorDataDict]
