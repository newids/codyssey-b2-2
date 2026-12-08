"""리스트 유틸 (담당: 팀원2).

>>> chunk([1, 2, 3, 4, 5], 2)
[[1, 2], [3, 4], [5]]
>>> unique([3, 1, 3, 2, 1])
[3, 1, 2]
"""
from typing import Hashable, List, Sequence, TypeVar

T = TypeVar("T")
H = TypeVar("H", bound=Hashable)


def chunk(items: Sequence[T], size: int) -> List[List[T]]:
    """size 개씩 나눈 새 리스트를 돌려준다."""
    if size <= 0:
        raise ValueError(f"size는 1 이상이어야 합니다 (입력: {size})")
    if size <= 0:
        raise ValueError(f"size는 1 이상이어야 합니다 (입력: {size})")
    return [list(items[i : i + size]) for i in range(0, len(items), size)]

s
def unique(items: Sequence[H]) -> List[H]:
    """순서를 유지하며 중복을 제거한 새 리스트를 돌려준다."""
    return list(dict.fromkeys(items))
