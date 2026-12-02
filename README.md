# codyssey-b2-2

친구 3~5명과 함께 프로그램 만드는 법 연습하기. Git/GitHub 협업 워크플로우(브랜치, Issue, PR, 리뷰, 충돌 해결, 트러블슈팅)를 실습한 팀 저장소다.

## 팀

| 이름 | GitHub | 담당 결과물 | 소개 |
| --- | --- | --- | --- |
| kim | `@<kim-id>` | `src/utils/math_utils.py` | [team/kim.md](team/kim.md) |
| lee | `@<lee-id>` | `src/utils/string_utils.py` | [team/lee.md](team/lee.md) |
| park | `@<park-id>` | `src/utils/list_utils.py` | [team/park.md](team/park.md) |
| choi | `@<choi-id>` | `src/utils/date_utils.py` | [team/choi.md](team/choi.md) |

## 브랜치 전략: GitHub Flow

`main`은 항상 배포 가능한 상태(테스트 통과)로 두고, 모든 작업은 `feature/<이름>-<주제>` 브랜치에서 PR로 병합한다.

우리 팀이 GitHub Flow를 선택한 이유:
1. 브랜치가 `main`과 `feature/*` 두 종류뿐이라 4명이 바로 익힐 수 있다.
2. 모든 변경이 PR을 거치므로 리뷰와 이슈 추적 기록이 한곳에 남는다.
3. 릴리스 주기가 없는 학습용 저장소에 develop/release 브랜치는 과하다.

자세한 규칙: [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)

## 결과물: 팀원별 유틸 함수 모음 (선택지 A)

| 모듈 | 함수 | 예시 |
| --- | --- | --- |
| `math_utils` | `clamp`, `average` | `clamp(15, 0, 10)` → `10` |
| `string_utils` | `slugify`, `truncate` | `slugify("Hello Git World")` → `'hello-git-world'` |
| `list_utils` | `chunk`, `unique` | `chunk([1,2,3,4,5], 2)` → `[[1,2],[3,4],[5]]` |
| `date_utils` | `days_between`, `is_weekend` | `days_between("2026-11-01", "2026-11-28")` → `27` |

```python
from src.utils.math_utils import clamp
from src.utils.string_utils import slugify

branch = "feature/kim-" + slugify("Add Math Utils")   # feature/kim-add-math-utils
```

## 실행과 검증 (Python 3.10+, 외부 패키지 없음)

```bash
python3 -m unittest discover -s tests -t . -v      # 단위 테스트
python3 -m doctest -v src/utils/*.py               # docstring 예시 검증
git config core.hooksPath .githooks                # 커밋 메시지 규칙 자동 검사 켜기
python3 -m tools.commit_lint --range origin/main..HEAD   # 내 브랜치 커밋 메시지 점검
```

## 폴더 구조

```text
src/utils/     팀원별 유틸 함수
tests/         단위 테스트 (unittest)
tools/         커밋 메시지 검사기 (commit_lint)
docs/          협업 문서 3종 + 히스토리 증빙
team/          팀원 소개
scripts/       시연·설정 스크립트 (임시 저장소에서 충돌/트러블슈팅 재현)
.github/       PR·이슈 템플릿, CODEOWNERS
```

## 제출물

[SUBMISSION.md](SUBMISSION.md)에 팀원별 Issue/PR, 문서, 증빙 링크를 모아 두었다.
