from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, SdkBaseModel
from .enums.confidence import ConfidenceOrStr
from .enums.kind import KindOrStr
from .enums.list_kind import ListKindOrStr
from .position import Position, PositionDict


class Entry(SdkBaseModel):
    source: Optional[str] = UNSET
    name: Optional[str] = UNSET
    measures: OptionalNullable[str] = UNSET
    """Restrictive measures, Polish source text. Lettered items are separated by newlines."""

    justification: OptionalNullable[str] = UNSET
    """Legal grounds, Polish source text. Paragraphs are separated by a blank line."""

    measures_i18n: Optional[Any] = UNSET
    justification_i18n: Optional[Any] = UNSET
    listed_on: OptionalNullable[Date] = UNSET
    removed_on: OptionalNullable[Date] = UNSET
    source_url: OptionalNullable[str] = UNSET
    kind: Optional[KindOrStr] = UNSET
    list_kind: Optional[ListKindOrStr] = UNSET
    programme: OptionalNullable[str] = UNSET
    """Sanctions programme, or the public function for PEP entries."""

    person_name: OptionalNullable[str] = UNSET
    person_slug: OptionalNullable[str] = UNSET
    person_role: OptionalNullable[str] = UNSET
    """Role of the person in this company (KRS)."""

    person_current: Optional[bool] = UNSET
    """Whether the role in this company is current."""

    confidence: Optional[ConfidenceOrStr] = UNSET
    positions: Optional[list[Position]] = UNSET
    """Public positions behind the PEP status (other than the role in this company)."""

    soe_role: Optional[Any] = UNSET
    soe_role_here: Optional[bool] = UNSET
    """The PEP status comes from the role in this company."""


class EntryDict(TypedDict):
    source: NotRequired[str]
    name: NotRequired[str]
    measures: NotRequired[str | None]
    justification: NotRequired[str | None]
    measures_i18n: NotRequired[Any]
    justification_i18n: NotRequired[Any]
    listed_on: NotRequired[Date | None]
    removed_on: NotRequired[Date | None]
    source_url: NotRequired[str | None]
    kind: NotRequired[KindOrStr]
    list_kind: NotRequired[ListKindOrStr]
    programme: NotRequired[str | None]
    person_name: NotRequired[str | None]
    person_slug: NotRequired[str | None]
    person_role: NotRequired[str | None]
    person_current: NotRequired[bool]
    confidence: NotRequired[ConfidenceOrStr]
    positions: NotRequired[list[PositionDict]]
    soe_role: NotRequired[Any]
    soe_role_here: NotRequired[bool]
