from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApiV1HooksResponse(SdkBaseModel):
    id: str
    """Webhook subscription id."""


class ApiV1HooksResponseDict(TypedDict):
    id: str
