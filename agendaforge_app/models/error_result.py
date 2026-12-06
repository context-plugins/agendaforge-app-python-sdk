from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ErrorResult(SdkBaseModel):
    index: int
    code: str
    message: str


class ErrorResultDict(TypedDict):
    index: int
    code: str
    message: str
