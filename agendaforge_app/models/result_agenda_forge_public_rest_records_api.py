from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact import Contact, ContactDict
from .enums.status_agenda_forge_public_rest_records_api import StatusAgendaForgePublicRestRecordsApiOrStr
from .error_result_agenda_forge_public_rest_records_api import (
    ErrorResultAgendaForgePublicRestRecordsApi,
    ErrorResultAgendaForgePublicRestRecordsApiDict,
)


class ResultAgendaForgePublicRestRecordsApi(SdkBaseModel):
    index: int
    """Position in the request array."""

    status: StatusAgendaForgePublicRestRecordsApiOrStr
    contact: Optional[Contact] = UNSET
    """Emitted identically by webhook deliveries, trigger samples, and the create response."""

    error: Optional[ErrorResultAgendaForgePublicRestRecordsApi] = UNSET
    """Present when status is "error"; same code vocabulary as top-level errors."""


class ResultAgendaForgePublicRestRecordsApiDict(TypedDict):
    index: int
    status: StatusAgendaForgePublicRestRecordsApiOrStr
    contact: NotRequired[ContactDict]
    error: NotRequired[ErrorResultAgendaForgePublicRestRecordsApiDict]
