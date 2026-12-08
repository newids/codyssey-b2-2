"""문자열 유틸 (담당: 팀원1).

>>> slugify("Hello Git World")
'hello-git-world'
>>> truncate("conflict resolution", 8)
'confl...'
"""
import re

_NON_WORD = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    """소문자 + 하이픈 형태로 바꾼다. 브랜치 이름 만들 때 쓴다."""
    return _NON_WORD.sub("-", text.lower()).strip("-")


def truncate(text: str, max_len: int, suffix: str = "...") -> str:
    """max_len을 넘으면 잘라서 suffix를 붙인다."""
    if max_len < len(suffix):
        raise ValueError(
            f"max_len({max_len})은 suffix 길이({len(suffix)}) 이상이어야 합니다"
        )

    if len(text) <= max_len:
        return text

    return text[: max_len - len(suffix)] + suffix


def snake_case(text: str) -> str:
    """소문자 + 밑줄 형태로 바꾼다. 파일·변수 이름 만들 때 쓴다.

    >>> snake_case("Hello Git World")
    'hello_git_world'
    """
    return _NON_WORD.sub("_", text.lower()).strip("_")
