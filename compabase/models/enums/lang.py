from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Lang(str, Enum):
    PL = "pl"
    EN = "en"
    DE = "de"

    __str__ = str.__str__


LangOrStr: TypeAlias = Annotated[Lang | str, open_enum_validator(Lang)]
