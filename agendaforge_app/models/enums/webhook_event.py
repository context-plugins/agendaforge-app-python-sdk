from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WebhookEvent(str, Enum):
    """Trigger event names accepted by POST /api/v1/hooks and GET /api/v1/triggers/{event}/sample."""

    CONTACT_ADDED = "contact.added"
    CONTACT_ADDED_TO_EVENT = "contact.added_to_event"
    CONTACT_UPDATED = "contact.updated"
    CONTACT_REMOVED = "contact.removed"
    SPONSOR_ADDED = "sponsor.added"
    SPONSOR_UPDATED = "sponsor.updated"
    SPONSOR_REMOVED = "sponsor.removed"
    SESSION_ADDED = "session.added"
    SESSION_UPDATED = "session.updated"
    SESSION_REMOVED = "session.removed"
    SPEAKER_CONFIRMED = "speaker.confirmed"
    SPEAKER_DECLINED = "speaker.declined"
    SUBMISSION_CREATED = "submission.created"
    SUBMISSION_STATUS_CHANGED = "submission.status_changed"
    REVIEW_COMPLETED = "review.completed"
    EVENT_PUBLISHED = "event.published"

    __str__ = str.__str__


WebhookEventOrStr: TypeAlias = Annotated[WebhookEvent | str, open_enum_validator(WebhookEvent)]
