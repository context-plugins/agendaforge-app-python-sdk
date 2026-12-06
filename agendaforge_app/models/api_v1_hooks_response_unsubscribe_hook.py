from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApiV1HooksResponseUnsubscribeHook(SdkBaseModel):
    success: bool


class ApiV1HooksResponseUnsubscribeHookDict(TypedDict):
    success: bool
