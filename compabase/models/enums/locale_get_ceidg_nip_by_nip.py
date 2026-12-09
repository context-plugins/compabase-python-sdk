from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocaleGetCeidgNipByNip(str, Enum):
    """Language for PKD labels and ``companySummary`` (one locale key in the response)."""

    PL = "pl"
    EN = "en"
    DE = "de"

    __str__ = str.__str__


LocaleGetCeidgNipByNipOrStr: TypeAlias = Annotated[
    LocaleGetCeidgNipByNip | str, open_enum_validator(LocaleGetCeidgNipByNip)
]
