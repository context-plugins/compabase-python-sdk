from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, SdkBaseModel


class Position(SdkBaseModel):
    title: Optional[str] = UNSET
    start: OptionalNullable[Date] = UNSET
    end: OptionalNullable[Date] = UNSET


class PositionDict(TypedDict):
    title: NotRequired[str]
    start: NotRequired[Date | None]
    end: NotRequired[Date | None]
