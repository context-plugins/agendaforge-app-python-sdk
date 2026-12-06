from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ErrorResultTicketsImportJob(SdkBaseModel):
    index: int
    """Zero-based position in the tickets array."""

    reference: str | None
    """The row's reference, or null when it is withheld."""

    code: str
    message: str


class ErrorResultTicketsImportJobDict(TypedDict):
    index: int
    reference: str | None
    code: str
    message: str
