from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompaniesKrsSanctionsResponse(SdkBaseModel):
    krs: str
    entity_id: UUID
    sanctions: Optional[Any] = UNSET


class CompaniesKrsSanctionsResponseDict(TypedDict):
    krs: str
    entity_id: UUID
    sanctions: NotRequired[Any]
