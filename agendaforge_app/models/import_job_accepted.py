from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ImportJobAccepted(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """Opaque job id."""

    type_: Literal["contacts_import"] = Field(default="contacts_import", alias="type")
    status: Literal["pending"] = "pending"
    total: int
    """Items accepted for processing."""

    status_url: str = Field(alias="statusUrl")
    """Poll this URL (GET, same authentication) for progress."""


class ImportJobAcceptedDict(TypedDict):
    job_id: str
    type_: Literal["contacts_import"]
    status: Literal["pending"]
    total: int
    status_url: str
