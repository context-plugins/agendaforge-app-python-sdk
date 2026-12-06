from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .contact_event_ref import ContactEventRef, ContactEventRefDict


class Contact(SdkBaseModel):
    """Emitted identically by webhook deliveries, trigger samples, and the create response."""

    id: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """speaker | sponsor | attendee | vendor | partner | exhibitor | other."""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    email: Optional[str] = UNSET
    phone: OptionalNullable[str] = UNSET
    company: OptionalNullable[str] = UNSET
    job_title: OptionalNullable[str] = Field(default=UNSET, alias="jobTitle")
    bio: OptionalNullable[str] = UNSET
    avatar_url: OptionalNullable[str] = Field(default=UNSET, alias="avatarUrl")
    location: OptionalNullable[str] = UNSET
    website: OptionalNullable[str] = UNSET
    social_links: OptionalNullable[dict[str, Any]] = Field(default=UNSET, alias="socialLinks")
    """Map of platform to URL."""

    expertise_areas: Optional[list[str]] = Field(default=UNSET, alias="expertiseAreas")
    tags: Optional[list[str]] = UNSET
    custom_fields: OptionalNullable[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    """Organization-defined custom fields."""

    source: OptionalNullable[str] = UNSET
    status: Optional[str] = UNSET
    rating: OptionalNullable[float] = UNSET
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """ISO-8601 UTC timestamp."""

    events: Optional[list[ContactEventRef]] = UNSET


class ContactDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    email: NotRequired[str]
    phone: NotRequired[str | None]
    company: NotRequired[str | None]
    job_title: NotRequired[str | None]
    bio: NotRequired[str | None]
    avatar_url: NotRequired[str | None]
    location: NotRequired[str | None]
    website: NotRequired[str | None]
    social_links: NotRequired[dict[str, Any] | None]
    expertise_areas: NotRequired[list[str]]
    tags: NotRequired[list[str]]
    custom_fields: NotRequired[dict[str, Any] | None]
    source: NotRequired[str | None]
    status: NotRequired[str]
    rating: NotRequired[float | None]
    created_at: NotRequired[str]
    events: NotRequired[list[ContactEventRefDict]]
