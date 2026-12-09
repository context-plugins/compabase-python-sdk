from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind1GetTenders(str, Enum):
    """Contract type."""

    SUPPLIES = "supplies"
    SERVICES = "services"
    WORKS = "works"

    __str__ = str.__str__


Kind1GetTendersOrStr: TypeAlias = Annotated[Kind1GetTenders | str, open_enum_validator(Kind1GetTenders)]
