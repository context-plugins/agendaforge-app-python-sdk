from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sponsor import Sponsor, SponsorDict


class ApiV1SponsorsResponse(SdkBaseModel):
    data: list[Sponsor]
    has_more: bool = Field(alias="hasMore")
    """True when another page exists after this one."""

    next_cursor: str | None = Field(alias="nextCursor")
    """Opaque cursor for the next page; pass it back as ?cursor=. Null on the last page."""


class ApiV1SponsorsResponseDict(TypedDict):
    data: list[SponsorDict]
    has_more: bool
    next_cursor: str | None
