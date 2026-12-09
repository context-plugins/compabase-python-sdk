from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LangGetNews(str, Enum):
    """Language of the returned titles."""

    PL = "pl"
    EN = "en"
    DE = "de"

    __str__ = str.__str__


LangGetNewsOrStr: TypeAlias = Annotated[LangGetNews | str, open_enum_validator(LangGetNews)]
