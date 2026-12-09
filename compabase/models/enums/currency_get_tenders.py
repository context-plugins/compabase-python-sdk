from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyGetTenders(str, Enum):
    """Currency of value filters and returned values."""

    PLN = "PLN"
    USD = "USD"
    EUR = "EUR"

    __str__ = str.__str__


CurrencyGetTendersOrStr: TypeAlias = Annotated[CurrencyGetTenders | str, open_enum_validator(CurrencyGetTenders)]
