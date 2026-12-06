from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SubscribeHookErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SubscribeHookError:
    def map(self, status_code: int, content: bytes) -> SubscribeHookErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


subscribe_hook_error_mapper: Final[ErrorMapper[SubscribeHookErrorBody]] = _SubscribeHookError()
