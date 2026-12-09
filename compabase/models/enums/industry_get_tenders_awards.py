from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndustryGetTendersAwards(str, Enum):
    """Industry filter."""

    IT = "it"
    CONSTRUCTION = "construction"
    MEDICINE = "medicine"

    __str__ = str.__str__


IndustryGetTendersAwardsOrStr: TypeAlias = Annotated[
    IndustryGetTendersAwards | str, open_enum_validator(IndustryGetTendersAwards)
]
