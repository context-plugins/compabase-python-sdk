from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LimitGetTenders(int, Enum):
    """Page size."""

    VALUE_6 = 6
    VALUE_20 = 20

    __str__ = str.__str__


LimitGetTendersOrInt: TypeAlias = Annotated[LimitGetTenders | int, open_enum_validator(LimitGetTenders)]
