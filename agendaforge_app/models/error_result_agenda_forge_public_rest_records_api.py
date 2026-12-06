from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ErrorResultAgendaForgePublicRestRecordsApi(SdkBaseModel):
    """Present when status is "error"; same code vocabulary as top-level errors."""

    code: str
    message: str


class ErrorResultAgendaForgePublicRestRecordsApiDict(TypedDict):
    code: str
    message: str
