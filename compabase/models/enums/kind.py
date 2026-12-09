from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind(str, Enum):
    """``person`` = a person linked to the company (board, proxy, owner, beneficial owner)."""

    ENTITY = "entity"
    PERSON = "person"

    __str__ = str.__str__


KindOrStr: TypeAlias = Annotated[Kind | str, open_enum_validator(Kind)]
