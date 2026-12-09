from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DirGetCompanies(str, Enum):
    """Sort direction for ``sort`` (``asc`` or ``desc``, default ``desc``)."""

    ASC = "asc"
    DESC = "desc"

    __str__ = str.__str__


DirGetCompaniesOrStr: TypeAlias = Annotated[DirGetCompanies | str, open_enum_validator(DirGetCompanies)]
