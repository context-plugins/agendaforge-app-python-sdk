from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .create_contact_request import CreateContactRequest, CreateContactRequestDict


class BatchContactsRequest(SdkBaseModel):
    contacts: list[CreateContactRequest]


class BatchContactsRequestDict(TypedDict):
    contacts: list[CreateContactRequestDict]
