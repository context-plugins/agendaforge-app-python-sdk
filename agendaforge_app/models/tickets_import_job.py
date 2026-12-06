from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_tickets_import_job import StatusTicketsImportJobOrStr
from .result_tickets_import_job import ResultTicketsImportJob, ResultTicketsImportJobDict


class TicketsImportJob(SdkBaseModel):
    """Returned by POST /api/v1/imports/tickets and by GET /api/v1/jobs/{id} for a tickets_import job."""

    job_id: str = Field(alias="jobId")
    """Opaque job id."""

    type_: Literal["tickets_import"] = Field(default="tickets_import", alias="type")
    status: StatusTicketsImportJobOrStr
    """completed in a 200 response; pending in a 202 response. Terminal states are completed and failed; keep polling
    until one is reached."""

    total: int
    """Tickets in the request."""

    status_url: str = Field(alias="statusUrl")
    """Poll this URL (GET, a key with tickets:import) for progress."""

    result: ResultTicketsImportJob


class TicketsImportJobDict(TypedDict):
    job_id: str
    type_: Literal["tickets_import"]
    status: StatusTicketsImportJobOrStr
    total: int
    status_url: str
    result: ResultTicketsImportJobDict
