from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetTenders(str, Enum):
    """Open tenders or awarded contracts."""

    OPEN = "open"
    AWARDED = "awarded"

    __str__ = str.__str__


StatusGetTendersOrStr: TypeAlias = Annotated[StatusGetTenders | str, open_enum_validator(StatusGetTenders)]
