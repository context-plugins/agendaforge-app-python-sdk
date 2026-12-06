from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .session_speaker_ref import SessionSpeakerRef, SessionSpeakerRefDict


class Session(SdkBaseModel):
    """Emitted identically by webhook deliveries, trigger samples, and the create response."""

    id: Optional[str] = UNSET
    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    event_name: Optional[str] = Field(default=UNSET, alias="eventName")
    event_number: OptionalNullable[float] = Field(default=UNSET, alias="eventNumber")
    org_id: Optional[str] = Field(default=UNSET, alias="orgId")
    title: Optional[str] = UNSET
    description: OptionalNullable[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    status: Optional[str] = UNSET
    track_id: OptionalNullable[str] = Field(default=UNSET, alias="trackId")
    track_name: OptionalNullable[str] = Field(default=UNSET, alias="trackName")
    room_id: OptionalNullable[str] = Field(default=UNSET, alias="roomId")
    room_name: OptionalNullable[str] = Field(default=UNSET, alias="roomName")
    start_time: OptionalNullable[str] = Field(default=UNSET, alias="startTime")
    end_time: OptionalNullable[str] = Field(default=UNSET, alias="endTime")
    duration: Optional[float] = UNSET
    """Minutes."""

    max_attendees: OptionalNullable[float] = Field(default=UNSET, alias="maxAttendees")
    tags: Optional[list[str]] = UNSET
    is_public: Optional[bool] = Field(default=UNSET, alias="isPublic")
    is_tentative: Optional[bool] = Field(default=UNSET, alias="isTentative")
    parent_session_id: OptionalNullable[str] = Field(default=UNSET, alias="parentSessionId")
    custom_fields: OptionalNullable[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    source: OptionalNullable[str] = UNSET
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """ISO-8601 UTC timestamp."""

    speakers: Optional[list[SessionSpeakerRef]] = UNSET


class SessionDict(TypedDict):
    id: NotRequired[str]
    event_id: NotRequired[str]
    event_name: NotRequired[str]
    event_number: NotRequired[float | None]
    org_id: NotRequired[str]
    title: NotRequired[str]
    description: NotRequired[str | None]
    type_: NotRequired[str]
    status: NotRequired[str]
    track_id: NotRequired[str | None]
    track_name: NotRequired[str | None]
    room_id: NotRequired[str | None]
    room_name: NotRequired[str | None]
    start_time: NotRequired[str | None]
    end_time: NotRequired[str | None]
    duration: NotRequired[float]
    max_attendees: NotRequired[float | None]
    tags: NotRequired[list[str]]
    is_public: NotRequired[bool]
    is_tentative: NotRequired[bool]
    parent_session_id: NotRequired[str | None]
    custom_fields: NotRequired[dict[str, Any] | None]
    source: NotRequired[str | None]
    created_at: NotRequired[str]
    speakers: NotRequired[list[SessionSpeakerRefDict]]
