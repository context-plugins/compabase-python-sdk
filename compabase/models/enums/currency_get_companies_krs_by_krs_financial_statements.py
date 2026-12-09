from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyGetCompaniesKrsByKrsFinancialStatements(str, Enum):
    """Currency of amounts inside ``insights`` and ``metric_summaries`` (statement figures keep their PLN/USD/EUR
    columns)."""

    PLN = "PLN"
    USD = "USD"
    EUR = "EUR"

    __str__ = str.__str__


CurrencyGetCompaniesKrsByKrsFinancialStatementsOrStr: TypeAlias = Annotated[
    CurrencyGetCompaniesKrsByKrsFinancialStatements | str,
    open_enum_validator(CurrencyGetCompaniesKrsByKrsFinancialStatements),
]
