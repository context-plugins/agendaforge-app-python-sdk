from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSessionRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The event the session belongs to; must be owned by the key's organization."""

    title: str
    status_id: Optional[str] = Field(default=UNSET, alias="statusId")
    """A session status id from this event. A session must be accepted before it can be scheduled."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """keynote | talk | panel | workshop | lightning | break | networking | social | placeholder | other. Defaults to
    "talk"."""

    description: Optional[str] = UNSET
    duration: Optional[float] = UNSET
    """Minutes; falls back to the type's default duration when omitted."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """ISO-8601 UTC timestamp."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """ISO-8601 UTC timestamp."""

    max_attendees: Optional[float] = Field(default=UNSET, alias="maxAttendees")
    is_public: Optional[bool] = Field(default=UNSET, alias="isPublic")
    tags: Optional[list[str]] = UNSET


class CreateSessionRequestDict(TypedDict):
    event_id: str
    title: str
    status_id: NotRequired[str]
    type_: NotRequired[str]
    description: NotRequired[str]
    duration: NotRequired[float]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    max_attendees: NotRequired[float]
    is_public: NotRequired[bool]
    tags: NotRequired[list[str]]
