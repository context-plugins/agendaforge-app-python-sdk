from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAgendaForgePublicRestRecordsApi(str, Enum):
    CREATED = "created"
    ERROR = "error"

    __str__ = str.__str__


StatusAgendaForgePublicRestRecordsApiOrStr: TypeAlias = Annotated[
    StatusAgendaForgePublicRestRecordsApi | str, open_enum_validator(StatusAgendaForgePublicRestRecordsApi)
]
