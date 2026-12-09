from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LangVariantImzano(str, Enum):
    """Language of summary, headlines and observations."""

    PL = "pl"
    EN = "en"
    DE = "de"

    __str__ = str.__str__


LangVariantImzanoOrStr: TypeAlias = Annotated[LangVariantImzano | str, open_enum_validator(LangVariantImzano)]
