# 유틸 함수 실습 재료

각자 자기 작업에서 `src/utils/`와 `tests/`로 복사해 쓰는 초안이다. 그대로 써도 되고 고쳐 써도 된다.

| 파일 | 쓰는 사람 | 작업 | 초안에 일부러 빠져 있는 검증 (리뷰어가 짚을 지점) |
| --- | --- | --- | --- |
| `math_utils.py`, `test_math_utils.py` | 팀장 | T5 | `average([])`가 `ZeroDivisionError`를 낸다 |
| `string_utils.py`, `test_string_utils.py` | 팀원1 | T6 | `truncate("hello", 2)`가 `max_len`보다 긴 `'hell...'`을 돌려준다 |
| `list_utils.py`, `test_list_utils.py` | 팀원2 | T7 | `chunk([1, 2], -1)`이 오류 없이 `[]`를 돌려준다 |
| `date_utils.py`, `test_date_utils.py` | 팀원2 | T10 | 없음 |
| `snippets/snake_case.py`, `snippets/test_snake_case.py` | 팀원1 | T9 | `string_utils.py`와 테스트 파일 끝에 덧붙인다 |
| `snippets/day_first_format.py`, `snippets/test_day_first_format.py` | 팀원2 | T10 | 병합 후 T11에서 되돌릴 커밋에 쓴다 |

빠진 검증은 리뷰 반영 실습에 쓴다. 리뷰어가 해당 줄에 코멘트를 남기면 작성자가 검증과 테스트를 추가 커밋으로 올린다. 고치는 방법은 각자의 가이드(`mission/guide/`)에 있다.
