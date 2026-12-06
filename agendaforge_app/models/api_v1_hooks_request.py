from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.webhook_event import WebhookEventOrStr


class ApiV1HooksRequest(SdkBaseModel):
    event: WebhookEventOrStr
    """Trigger event names accepted by POST /api/v1/hooks and GET /api/v1/triggers/{event}/sample."""

    target_url: str = Field(alias="targetUrl")
    """The http(s) URL deliveries are POSTed to."""


class ApiV1HooksRequestDict(TypedDict):
    event: WebhookEventOrStr
    target_url: str
