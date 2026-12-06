from __future__ import annotations

from typing import Annotated, Any, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..contact import Contact, ContactDict
from ..session import Session, SessionDict
from ..sponsor import Sponsor, SponsorDict

ApiV1TriggersSampleResponse: TypeAlias = Annotated[
    Contact | Session | Sponsor | dict[str, Any] | Unknown, Field(union_mode="left_to_right")
]

ApiV1TriggersSampleResponseDict: TypeAlias = ContactDict | SessionDict | SponsorDict | dict[str, Any]
