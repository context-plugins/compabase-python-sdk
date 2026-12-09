from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyVariantThixfy(str, Enum):
    """Display/filter currency context for financial threshold filters. Allowed values: ``PLN``, ``USD``, ``EUR``
    (case-insensitive). Default is ``PLN``. For ``revenue_min`` / ``revenue_max``, the API applies thresholds against: -
    ``revenue_total`` when ``currency=PLN`` - ``revenue_total_usd`` when ``currency=USD`` - ``revenue_total_eur`` when
    ``currency=EUR``"""

    PLN = "PLN"
    USD = "USD"
    EUR = "EUR"

    __str__ = str.__str__


CurrencyVariantThixfyOrStr: TypeAlias = Annotated[
    CurrencyVariantThixfy | str, open_enum_validator(CurrencyVariantThixfy)
]
