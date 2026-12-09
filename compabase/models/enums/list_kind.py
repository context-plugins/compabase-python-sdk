from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ListKind(str, Enum):
    SANCTIONS = "sanctions"
    PEP = "pep"

    __str__ = str.__str__


ListKindOrStr: TypeAlias = Annotated[ListKind | str, open_enum_validator(ListKind)]
