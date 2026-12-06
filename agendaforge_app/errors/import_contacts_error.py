from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ImportContactsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ImportContactsError:
    def map(self, status_code: int, content: bytes) -> ImportContactsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


import_contacts_error_mapper: Final[ErrorMapper[ImportContactsErrorBody]] = _ImportContactsError()
