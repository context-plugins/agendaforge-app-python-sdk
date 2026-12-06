from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_result_tickets_import_job import ErrorResultTicketsImportJob, ErrorResultTicketsImportJobDict


class ResultTicketsImportJob(SdkBaseModel):
    total: int
    processed: int
    """Rows handled so far, failed rows included; equals total when done."""

    created: int
    """New tickets."""

    updated: int
    """Existing tickets that changed."""

    unchanged: int
    """Existing tickets with nothing to change."""

    cancelled: int
    """Tickets cancelled or refunded."""

    restored: int
    """Cancelled or refunded tickets made valid again."""

    failed: int
    """Rows not applied."""

    errors: list[ErrorResultTicketsImportJob]
    """Row failures (first 50). code is one of missing_reference, reference_too_long, reference_mangled,
    reference_reserved, duplicate_reference, missing_name, invalid_email, missing_ticket_type, unknown_status,
    scan_key_reserved, scan_key_length, scan_key_taken, invalid_date, field_too_long, missing_fields, checked_in,
    event_full, type_catalogue_full. A job that stops early reports one CONFLICT entry and status failed."""


class ResultTicketsImportJobDict(TypedDict):
    total: int
    processed: int
    created: int
    updated: int
    unchanged: int
    cancelled: int
    restored: int
    failed: int
    errors: list[ErrorResultTicketsImportJobDict]
