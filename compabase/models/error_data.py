from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class ErrorData(SdkBaseModel):
    code: Optional[CodeOrStr] = UNSET
    message: Optional[str] = UNSET
    details: Optional[dict[str, Any]] = UNSET


class ErrorDataDict(TypedDict):
    code: NotRequired[CodeOrStr]
    message: NotRequired[str]
    details: NotRequired[dict[str, Any]]
