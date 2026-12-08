"""날짜 유틸 (담당: 팀원2). 날짜는 ISO 형식(YYYY-MM-DD) 문자열을 받는다.

>>> days_between("2026-11-01", "2026-11-28")
27
>>> is_weekend("2026-11-28")
True
"""
from datetime import date

_SATURDAY = 5


def _parse(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as error:
        raise ValueError(f"YYYY-MM-DD 형식이 아닙니다: {value!r}") from error


def days_between(start: str, end: str) -> int:
    """end - start 일수. end가 앞이면 음수."""
    return (_parse(end) - _parse(start)).days


def is_weekend(value: str) -> bool:
    """토·일이면 True."""
    return _parse(value).weekday() >= _SATURDAY


def format_day_first(value: str) -> str:
    """ISO 날짜를 일/월/연 순서로 바꾼다.

    >>> format_day_first("2026-11-28")
    '28/11/2026'
    """
    return _parse(value).strftime("%d/%m/%Y")
