from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LangGetCompaniesKrsByKrs(str, Enum):
    """Language of ``company_summary``, ``companyNiche`` and of translated labels (default pl for ``company_summary``,
    en for ``companyNiche`` and labels). When the description is missing in that language, ``company_summary`` falls
    back to en, pl, de."""

    PL = "pl"
    EN = "en"
    DE = "de"

    __str__ = str.__str__


LangGetCompaniesKrsByKrsOrStr: TypeAlias = Annotated[
    LangGetCompaniesKrsByKrs | str, open_enum_validator(LangGetCompaniesKrsByKrs)
]
