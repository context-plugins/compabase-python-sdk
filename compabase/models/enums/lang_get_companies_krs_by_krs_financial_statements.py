from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LangGetCompaniesKrsByKrsFinancialStatements(str, Enum):
    """Language of ``insights`` and ``metric_summaries``."""

    PL = "pl"
    EN = "en"
    DE = "de"

    __str__ = str.__str__


LangGetCompaniesKrsByKrsFinancialStatementsOrStr: TypeAlias = Annotated[
    LangGetCompaniesKrsByKrsFinancialStatements | str, open_enum_validator(LangGetCompaniesKrsByKrsFinancialStatements)
]
