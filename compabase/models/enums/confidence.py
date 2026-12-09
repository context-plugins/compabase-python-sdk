from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Confidence(str, Enum):
    """``confirmed`` = PESEL or full birth date, ``likely`` = name and birth year. Name-only matches are not
    published."""

    CONFIRMED = "confirmed"
    LIKELY = "likely"

    __str__ = str.__str__


ConfidenceOrStr: TypeAlias = Annotated[Confidence | str, open_enum_validator(Confidence)]
