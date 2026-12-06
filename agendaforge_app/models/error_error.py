from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_with_code import ErrorWithCode, ErrorWithCodeDict


class ErrorError(SdkBaseModel):
    """Every non-2xx response carries this JSON shape. The code is machine-readable; the message is a human-readable
    resolution hint."""

    error: ErrorWithCode


class ErrorErrorDict(TypedDict):
    error: ErrorWithCodeDict
