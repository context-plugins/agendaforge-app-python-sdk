from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .contact_summary import ContactSummary, ContactSummaryDict


class Sponsor(SdkBaseModel):
    """Emitted identically by webhook deliveries, trigger samples, and the create response."""

    id: Optional[str] = UNSET
    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    org_id: Optional[str] = Field(default=UNSET, alias="orgId")
    name: Optional[str] = UNSET
    tier_id: OptionalNullable[str] = Field(default=UNSET, alias="tierId")
    tier_name: OptionalNullable[str] = Field(default=UNSET, alias="tierName")
    website: OptionalNullable[str] = UNSET
    description: OptionalNullable[str] = UNSET
    logo_url: OptionalNullable[str] = Field(default=UNSET, alias="logoUrl")
    logo_light_url: OptionalNullable[str] = Field(default=UNSET, alias="logoLightUrl")
    has_booth: Optional[bool] = Field(default=UNSET, alias="hasBooth")
    assigned_portal: OptionalNullable[str] = Field(default=UNSET, alias="assignedPortal")
    primary_contact_id: OptionalNullable[str] = Field(default=UNSET, alias="primaryContactId")
    primary_contact: OptionalNullable[ContactSummary] = Field(default=UNSET, alias="primaryContact")
    custom_fields: OptionalNullable[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    submission_id: OptionalNullable[str] = Field(default=UNSET, alias="submissionId")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """ISO-8601 UTC timestamp."""


class SponsorDict(TypedDict):
    id: NotRequired[str]
    event_id: NotRequired[str]
    org_id: NotRequired[str]
    name: NotRequired[str]
    tier_id: NotRequired[str | None]
    tier_name: NotRequired[str | None]
    website: NotRequired[str | None]
    description: NotRequired[str | None]
    logo_url: NotRequired[str | None]
    logo_light_url: NotRequired[str | None]
    has_booth: NotRequired[bool]
    assigned_portal: NotRequired[str | None]
    primary_contact_id: NotRequired[str | None]
    primary_contact: NotRequired[ContactSummaryDict | None]
    custom_fields: NotRequired[dict[str, Any] | None]
    submission_id: NotRequired[str | None]
    created_at: NotRequired[str]
