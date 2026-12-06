from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .ticket_import_row import TicketImportRow, TicketImportRowDict


class ImportTicketsRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The event to import into; must be owned by the key's organization, activated, and set up for imported tickets."""

    tickets: list[TicketImportRow]
    confirm_checked_in_cancels: bool = Field(default=False, alias="confirmCheckedInCancels")
    """A ticket that has already been checked in is cancelled or refunded only when this is true. Otherwise that row
    fails with the checked_in code."""


class ImportTicketsRequestDict(TypedDict):
    event_id: str
    tickets: list[TicketImportRowDict]
    confirm_checked_in_cancels: NotRequired[bool]
