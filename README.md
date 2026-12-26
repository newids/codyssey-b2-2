# codyssey-b2-2

3명이 한 팀으로 Git/GitHub 협업 워크플로우(브랜치, Issue, PR, 리뷰, 충돌 해결, 트러블슈팅)를 실습하는 저장소다.

> 미션을 시작하는 팀원은 [mission/README.md](mission/README.md)부터 읽는다. 가이드, 학습 자료, 평가 준비물, 평가 항목 답변서가 그 아래에 있다.

## 팀

| 역할 | 브랜치에 쓰는 이름 | GitHub | 담당 결과물 |
| --- | --- | --- | --- |
| 팀장 | `leader` | `@newids` | `math_utils` |
| 팀원1 | `member1` | `@hyun02063185-AX-beginner` | `string_utils` |
| 팀원2 | `member2` | `@ellysuh22` | `list_utils`, `date_utils` |

역할별 담당은 [team/README.md](team/README.md)에 있다.

## 브랜치 전략: GitHub Flow

`main`은 항상 배포 가능한 상태(테스트 통과)로 두고, 모든 작업은 `feature/<이름>-<주제>` 브랜치에서 PR로 병합한다.

우리 팀이 GitHub Flow를 선택한 이유:
1. 브랜치가 `main`과 `feature/*` 두 종류뿐이라 3명이 바로 익힐 수 있다.
2. 모든 변경이 PR을 거치므로 리뷰와 이슈 추적 기록이 한곳에 남는다.
3. 릴리스 주기가 없는 학습용 저장소에 develop/release 브랜치는 과하다.

자세한 규칙: [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)

## 결과물: 팀원별 유틸 함수 모음 (선택지 A)

각 모듈은 담당자가 PR로 추가한다. 사용 예시는 모듈 docstring에 있고 `doctest`로 검증한다.

| 모듈 | 담당 | 함수 | 예시 |
| --- | --- | --- | --- |
| `math_utils` | 팀장 | `clamp`, `average` | `clamp(15, 0, 10)` → `10` |
| `string_utils` | 팀원1 | `slugify`, `truncate`, `snake_case` | `slugify("Hello Git World")` → `'hello-git-world'` |
| `list_utils` | 팀원2 | `chunk`, `unique` | `chunk([1,2,3,4,5], 2)` → `[[1,2],[3,4],[5]]` |
| `date_utils` | 팀원2 | `days_between`, `is_weekend` | `days_between("2026-11-01", "2026-11-28")` → `27` |

```python
from src.toolkit.math_utils import clamp
from src.toolkit.string_utils import slugify

branch = "feature/leader-" + slugify("Add Math Utils")   # feature/leader-add-math-utils
```

## 실행과 검증 (Python 3.10+, 외부 패키지 없음)

```bash
python3 -m unittest discover -s tests -t . -v            # 단위 테스트
python3 -m doctest -v src/toolkit/*.py                     # docstring 예시 검증
git config core.hooksPath .githooks                      # 커밋 메시지 규칙 자동 검사 켜기
python3 -m tools.commit_lint --range origin/main..HEAD   # 내 브랜치 커밋 메시지 점검
python3 -m tools.check_progress                          # 팀원별 PR·리뷰 기준 충족 여부 점검
```

## 폴더 구조

```text
src/toolkit/     팀원별 유틸 함수
tests/         단위 테스트 (unittest)
tools/         커밋 메시지 검사기, 진행 상황 점검기
docs/          협업 문서 3종 + 히스토리 증빙
team/          팀 구성과 역할
scripts/       저장소 설정, 시연, 예행연습 스크립트
demo/          평가용 시연 재생기, 가이드 영상, 평가 답변 영상 (demo/README.md)
mission/       미션 수행 자료 (가이드, 학습 자료, 평가 준비물, 답변서, 실습 재료)
.github/       PR·이슈 템플릿, CODEOWNERS
```

## 시연 자료

- [시연 재생기](https://newids.github.io/codyssey-b2-2/): 시연 대본을 명령 하나씩 재생한다
- [가이드 영상](https://newids.github.io/codyssey-b2-2/video/): 미션 수행 과정과 결과 (2분 10초)
- [평가 답변 영상](https://newids.github.io/codyssey-b2-2/evaluation/): 평가 질문 22개와 답변 (8분 27초). 질문별로 골라 볼 수 있다

## 제출물

[SUBMISSION.md](SUBMISSION.md)에 팀원별 Issue/PR, 문서, 증빙 링크를 모은다.
