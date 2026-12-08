"""숫자 유틸 (담당: 팀장).

>>> clamp(15, 0, 10)
10
>>> average([1, 2, 3, 4])
2.5
"""
from typing import Iterable


def clamp(value: float, low: float, high: float) -> float:
    """value를 [low, high] 범위로 제한한다."""
    if low > high:
        raise ValueError(f"low({low})가 high({high})보다 클 수 없습니다")
    return max(low, min(value, high))


def average(numbers: Iterable[float]) -> float:
    """평균을 돌려준다. 입력 목록은 수정하지 않는다."""
    values = tuple(numbers)

    # src/utils/math_utils.py 의 average 안, values = tuple(numbers) 다음 줄에 추가
    if not values:
        raise ValueError("빈 목록의 평균은 계산할 수 없습니다")

    return sum(values) / len(values)
