from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ContactEventRef(SdkBaseModel):
    """An event a contact is a member of."""

    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    event_name: Optional[str] = Field(default=UNSET, alias="eventName")
    event_number: OptionalNullable[float] = Field(default=UNSET, alias="eventNumber")
    role: Optional[str] = UNSET
    status: Optional[str] = UNSET


class ContactEventRefDict(TypedDict):
    event_id: NotRequired[str]
    event_name: NotRequired[str]
    event_number: NotRequired[float | None]
    role: NotRequired[str]
    status: NotRequired[str]
