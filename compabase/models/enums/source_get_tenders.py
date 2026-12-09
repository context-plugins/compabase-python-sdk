from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceGetTenders(str, Enum):
    """National (BZP) or EU (TED) notices."""

    NATIONAL = "national"
    EU = "eu"

    __str__ = str.__str__


SourceGetTendersOrStr: TypeAlias = Annotated[SourceGetTenders | str, open_enum_validator(SourceGetTenders)]
