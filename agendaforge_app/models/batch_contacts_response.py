from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_agenda_forge_public_rest_records_api import (
    ResultAgendaForgePublicRestRecordsApi,
    ResultAgendaForgePublicRestRecordsApiDict,
)
from .summary import Summary, SummaryDict


class BatchContactsResponse(SdkBaseModel):
    results: list[ResultAgendaForgePublicRestRecordsApi]
    """One entry per input item, in input order."""

    summary: Summary


class BatchContactsResponseDict(TypedDict):
    results: list[ResultAgendaForgePublicRestRecordsApiDict]
    summary: SummaryDict
