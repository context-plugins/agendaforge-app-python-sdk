from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSponsorRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The event the sponsor belongs to; must be owned by the key's organization."""

    name: str
    website: Optional[str] = UNSET
    description: Optional[str] = UNSET
    has_booth: Optional[bool] = Field(default=UNSET, alias="hasBooth")
    tier_id: Optional[str] = Field(default=UNSET, alias="tierId")
    """A sponsor tier id scoped to the same event; validated server-side."""


class CreateSponsorRequestDict(TypedDict):
    event_id: str
    name: str
    website: NotRequired[str]
    description: NotRequired[str]
    has_booth: NotRequired[bool]
    tier_id: NotRequired[str]
