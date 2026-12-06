from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_result import ErrorResult, ErrorResultDict


class Result(SdkBaseModel):
    total: int
    processed: int
    """Items handled so far; equals total when done."""

    created: int
    failed: int
    errors: list[ErrorResult]
    """Per-item failures (first 50), each with the failing input index."""


class ResultDict(TypedDict):
    total: int
    processed: int
    created: int
    failed: int
    errors: list[ErrorResultDict]
