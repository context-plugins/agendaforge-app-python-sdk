from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Summary(SdkBaseModel):
    total: int
    created: int
    failed: int


class SummaryDict(TypedDict):
    total: int
    created: int
    failed: int
