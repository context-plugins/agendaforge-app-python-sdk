from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionSpeakerRef(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="contactId")
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    email: Optional[str] = UNSET
    role: Optional[str] = UNSET
    is_confirmed: Optional[bool] = Field(default=UNSET, alias="isConfirmed")


class SessionSpeakerRefDict(TypedDict):
    contact_id: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    email: NotRequired[str]
    role: NotRequired[str]
    is_confirmed: NotRequired[bool]
