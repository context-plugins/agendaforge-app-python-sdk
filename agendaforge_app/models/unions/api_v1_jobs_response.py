from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..job import Job, JobDict
from ..tickets_import_job import TicketsImportJob, TicketsImportJobDict

ApiV1JobsResponse: TypeAlias = Annotated[Job | TicketsImportJob | Unknown, Field(union_mode="left_to_right")]

ApiV1JobsResponseDict: TypeAlias = JobDict | TicketsImportJobDict
