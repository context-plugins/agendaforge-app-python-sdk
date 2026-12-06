from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Answer(SdkBaseModel):
    label: str
    """Question label; up to 120 characters are kept."""

    value: str
    """Answer; up to 300 characters are kept."""


class AnswerDict(TypedDict):
    label: str
    value: str
