from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status import StatusOrStr
from .result import Result, ResultDict


class Job(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    type_: Literal["contacts_import"] = Field(default="contacts_import", alias="type")
    status: StatusOrStr
    """Terminal states are completed and failed; keep polling until one is reached."""

    created_at: str = Field(alias="createdAt")
    """ISO-8601 UTC timestamp."""

    completed_at: str | None = Field(alias="completedAt")
    """ISO-8601 UTC timestamp; null until the job reaches a terminal state."""

    result: Result


class JobDict(TypedDict):
    job_id: str
    type_: Literal["contacts_import"]
    status: StatusOrStr
    created_at: str
    completed_at: str | None
    result: ResultDict
