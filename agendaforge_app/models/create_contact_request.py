from __future__ import annotations

from pydantic import EmailStr, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateContactRequest(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """speaker | sponsor | attendee | vendor | partner | exhibitor | other. Defaults to "attendee"."""

    first_name: str = Field(alias="firstName")
    last_name: str = Field(alias="lastName")
    email: EmailStr
    phone: Optional[str] = UNSET
    company: Optional[str] = UNSET
    job_title: Optional[str] = Field(default=UNSET, alias="jobTitle")


class CreateContactRequestDict(TypedDict):
    type_: NotRequired[str]
    first_name: str
    last_name: str
    email: EmailStr
    phone: NotRequired[str]
    company: NotRequired[str]
    job_title: NotRequired[str]
