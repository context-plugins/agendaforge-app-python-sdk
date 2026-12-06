from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApiV1MeResponse(SdkBaseModel):
    org_id: str = Field(alias="orgId")
    """Opaque organization id."""

    org_name: str = Field(alias="orgName")
    """Display name of the organization."""


class ApiV1MeResponseDict(TypedDict):
    org_id: str
    org_name: str
