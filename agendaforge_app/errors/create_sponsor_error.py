from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

CreateSponsorErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _CreateSponsorError:
    def map(self, status_code: int, content: bytes) -> CreateSponsorErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


create_sponsor_error_mapper: Final[ErrorMapper[CreateSponsorErrorBody]] = _CreateSponsorError()
