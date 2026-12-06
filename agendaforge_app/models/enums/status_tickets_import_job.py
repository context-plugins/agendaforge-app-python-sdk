from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTicketsImportJob(str, Enum):
    """completed in a 200 response; pending in a 202 response. Terminal states are completed and failed; keep polling
    until one is reached."""

    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

    __str__ = str.__str__


StatusTicketsImportJobOrStr: TypeAlias = Annotated[
    StatusTicketsImportJob | str, open_enum_validator(StatusTicketsImportJob)
]
