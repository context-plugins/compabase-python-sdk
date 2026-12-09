from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SoeRole(str, Enum):
    """For boards of state-owned companies, the board role behind the PEP status."""

    PRESIDENT = "president"
    CHAIR = "chair"
    MANAGEMENT = "management"
    SUPERVISORY = "supervisory"

    __str__ = str.__str__


SoeRoleOrStr: TypeAlias = Annotated[SoeRole | str, open_enum_validator(SoeRole)]
