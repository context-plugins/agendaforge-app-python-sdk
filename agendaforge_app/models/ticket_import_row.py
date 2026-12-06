from __future__ import annotations

from pydantic import EmailStr, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .answer import Answer, AnswerDict
from .unions.purchased_at import PurchasedAt, PurchasedAtDict


class TicketImportRow(SdkBaseModel):
    """One ticket. Unknown fields are ignored. A new reference needs a name (name, or firstName and lastName) and a
    ticketType; a reference that already exists may carry only what changed. Row problems fail only that row."""

    reference: str
    """Your system's ticket or order line id. It is how a later request updates or cancels the same ticket, so keep it
    stable."""

    name: Optional[str] = UNSET
    """Full name; split into first and last name. Ignored when firstName or lastName is sent. 120 characters at most."""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    email: Optional[EmailStr] = UNSET
    company: Optional[str] = UNSET
    title: Optional[str] = UNSET
    """Job title."""

    ticket_type: Optional[str] = Field(default=UNSET, alias="ticketType")
    """Ticket type name. An unknown name creates the type. At most 50 different values per request."""

    status: Optional[str] = UNSET
    """Case-insensitive. Valid: valid, active, paid, complete, completed, confirmed, attending, issued. Cancelled:
    cancelled, canceled, void, voided. Refunded: refunded, refund. Any other word fails the row with unknown_status."""

    table: Optional[str] = UNSET
    seat: Optional[str] = UNSET
    scan_key: Optional[str] = Field(default=UNSET, alias="scanKey")
    """Optional. The value inside the attendee's existing QR code, so it scans at the door. Must be unique within the
    event. Stored only as a hash."""

    purchased_at: Optional[PurchasedAt] = Field(default=UNSET, alias="purchasedAt")
    """Purchase date as a date string (e.g. 2026-11-04) or a millisecond timestamp."""

    answers: Optional[list[Answer]] = UNSET
    """Registration answers to keep with the ticket."""


class TicketImportRowDict(TypedDict):
    reference: str
    name: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    email: NotRequired[EmailStr]
    company: NotRequired[str]
    title: NotRequired[str]
    ticket_type: NotRequired[str]
    status: NotRequired[str]
    table: NotRequired[str]
    seat: NotRequired[str]
    scan_key: NotRequired[str]
    purchased_at: NotRequired[PurchasedAtDict]
    answers: NotRequired[list[AnswerDict]]
