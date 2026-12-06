from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ContactSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    email: Optional[str] = UNSET
    phone: OptionalNullable[str] = UNSET
    company: OptionalNullable[str] = UNSET
    job_title: OptionalNullable[str] = Field(default=UNSET, alias="jobTitle")


class ContactSummaryDict(TypedDict):
    id: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    email: NotRequired[str]
    phone: NotRequired[str | None]
    company: NotRequired[str | None]
    job_title: NotRequired[str | None]
