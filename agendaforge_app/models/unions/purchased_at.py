from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

PurchasedAt: TypeAlias = Annotated[str | float | Unknown, Field(union_mode="left_to_right")]
"""Purchase date as a date string (e.g. 2026-11-04) or a millisecond timestamp."""

PurchasedAtDict: TypeAlias = str | float
