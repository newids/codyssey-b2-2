

def snake_case(text: str) -> str:
    """소문자 + 밑줄 형태로 바꾼다. 파일·변수 이름 만들 때 쓴다.

    >>> snake_case("Hello Git World")
    'hello_git_world'
    """
    return _NON_WORD.sub("_", text.lower()).strip("_")
