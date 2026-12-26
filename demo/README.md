# 시연 재생기와 모션 그래픽

모두 브라우저로 바로 열린다. 설치할 것은 없다. 인터넷이 없으면 기본 글꼴로 보인다.

| 파일 | 쓰는 때 | 내용 |
| --- | --- | --- |
| [player/index.html](player/index.html) | 평가 시연 | [시연 대본](../mission/prep/demo-script.md) 6단계를 명령 하나씩 재생한다 |
| [video/index.html](video/index.html) | 시작 전 소개 | 미션 수행 과정과 결과를 2분 10초 영상으로 보여 준다. 음악, 효과음, 나레이션이 나온다 |
| [evaluation/index.html](evaluation/index.html) | 질의응답 준비와 평가 | [평가 질문](../mission/spec/B2-2-evaluation.md) 22개를 하나씩 보여 주고 답한다. 8분 27초이고 질문별로 골라 볼 수 있다 |

세 화면은 서로 이어지는 링크와 저장소 링크(GitHub 아이콘)가 있어 오갈 수 있다.

웹 주소는 `main`에 병합되어 배포가 끝나면 열린다.

- 시연 재생기: https://newids.github.io/codyssey-b2-2/ (`player/`로 이동한다)
- 모션 그래픽: https://newids.github.io/codyssey-b2-2/video/
- 평가 답변 영상: https://newids.github.io/codyssey-b2-2/evaluation/ (주소 끝에 `#2-3`을 붙이면 그 질문에서 시작한다)
- 영상 파일: https://newids.github.io/codyssey-b2-2/video/walkthrough.mp4 , https://newids.github.io/codyssey-b2-2/evaluation/evaluation.mp4

## 시연 재생기

명령을 실행할 때마다 커밋 그래프, 브랜치 포인터, 스테이지, 충돌 파일이 어떻게 바뀌는지 보여 준다. 위쪽에는 지금 일어난 일과 말할 사람, 말할 내용이 나온다.

| 조작 | 동작 |
| --- | --- |
| Space | 재생 / 일시 정지 |
| ← → (Enter) | 이전 / 다음 명령 |
| 1~6 | 대본의 해당 단계로 이동 |
| Q | 평가 질문 22개에서 골라 관련 화면으로 이동. 답변자와 답의 핵심이 함께 나온다 |

발표자가 직접 넘기려면 `명령마다 멈춤`을 켠다.

화면의 명령, 출력, Git 상태는 `scripts/demo_*.sh`를 임시 폴더에서 실제로 실행해 기록한 것이다. 커밋 시각을 고정했으므로 해시가 항상 같고, 스크립트를 직접 실행했을 때의 해시와는 다르다. 1, 2단계는 GitHub 기록(`github.json`)을 쓴다.

## 모션 그래픽

`소리와 함께 재생`을 누르면 시작한다. Space로 재생하거나 멈추고, ← →로 장면을 옮기고, M으로 소리를 끈다. PR 순서, 리뷰 문장, 충돌 마커, 테스트 수는 GitHub 기록과 `docs/`, 실제 실행 결과에서 읽는다.
연출은 [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)(Apache-2.0)의 레시피 문서를 참고해 새로 구현했다.

| 장면 | 참고한 레시피 | 연출 |
| --- | --- | --- |
| 소개 | typewriter-moves | "각자 고칩니다"를 지우고 "PR로 합칩니다"로 고쳐 쓴다 |
| 역할 | element-body-moves | 역할 카드를 한 장씩 들고 그림자는 책상에 남는다 |
| 리뷰 | glass-pill-dictation-typing | 명령을 치는 동안 입력창의 빛이 꺼진다 |
| 이름 변경 | integration-hub-map | `src/utils`가 뒤집혀 `src/toolkit`이 되고 모듈이 동시에 이어진다 |
| 둘러보기 | graze-face-tour | 병합 기록 위를 낮게 날면 PR 카드가 차례로 내려앉는다 |
| 테스트 | list-stack-press | 테스트 묶음이 쌓이며 더미를 누르고 숫자가 올라간다 |
| 요약 | word-relay-filmstrip | 증거 화면이 한 칸씩 넘어가며 동사가 바뀐다 |
| 완성 | vertical-word-roll-blur-cycle | 끝말이 세로로 굴러 `main`에 멈춘다 |

충돌 #1, #2와 되돌리기 장면은 이 저장소에 맞게 따로 만들었다.

### 소리

`index.html`은 옆에 있는 `walkthrough.m4a`를 재생한다. 두 파일을 같은 폴더에 두어야 소리가 나온다.

- 배경 음악과 효과음: 외부 음원 없이 `sound.py`가 합성한다. 효과음 시각은 `film_cues.js`가 화면 연출과 같은 값에서 계산한다. 말하는 동안에는 음악과 효과음을 줄인다.
- 나레이션: 공개 모델 [Supertonic 3](https://huggingface.co/Supertone/supertonic-3)(OpenRAIL-M)으로 만든 **AI 음성**이다. 대본은 `narration.py`에 있고, 음성 파일은 `voice/`에 있다.

### 영상 파일

`walkthrough.mp4`는 용량이 커서 저장소에 넣지 않는다. `demo/`가 바뀐 채 `main`에 병합되면 GitHub Actions(`.github/workflows/pages.yml`)가 새로 녹화해 GitHub Pages에 올린다. 화면과 소리가 그대로면 전에 녹화한 영상을 다시 쓴다.
처음 한 번은 저장소의 Settings → Pages → Source를 `GitHub Actions`로 바꿔야 한다.

## 평가 답변 영상

질문 카드가 먼저 나오고, 카드가 걷힌 다음 답변이 나온다. 플레이어에서 질문 번호나 답변 문장을 누르면 그 대목부터 재생하고, 근거 파일로 바로 갈 수 있다. 영상 파일이 없어도 질문과 답변은 글로 읽을 수 있다.

| 파일 | 하는 일 |
| --- | --- |
| `answers.py` | 답변 문장, 읽는 말, 근거 파일 |
| `evidence.py`, `facts.json` | 화면에 나오는 값. Git 기록, `docs/`, 점검 도구의 결과에서 읽고, 답변과 어긋나면 오류를 낸다. `facts.json`은 GitHub에서 확인한 값이다 (2026-12-27, PR #29까지) |
| `frame.js`, `part1.js`~`part4.js`, `stage.js` | 화면. 그리기 도구는 `video/film_engine.js`를 같이 쓴다 |
| `stage.html` | 녹화할 화면 (자동 생성) |
| `index.html`, `chapters.json` | 플레이어와 질문별 시작 시각 (자동 생성) |

질문은 원본 파일에서 그대로 읽는다. 문서와 기록이 다르면 기록을 따랐다. 실제 사례가 없는 답변(4-1)과 가정한 상황(3-1)은 화면에 그렇다고 적었다.

연출은 1-1 integration-hub-map, 1-2 graze-face-tour, 1-4 list-stack-press, 2-1 element-body-moves, 3-2 word-relay-filmstrip, 3-4·4-2·4-3 glass-pill-dictation-typing, 시작 typewriter-moves, 마무리 vertical-word-roll-blur-cycle을 참고해 새로 구현했다.

`evaluation.mp4`도 저장소에 넣지 않고 배포할 때 녹화한다. 가이드 영상과는 따로 보관하므로 한쪽만 고치면 그쪽만 다시 녹화한다.

## 다시 만들기

스크립트, 문서, 설명 문구, 템플릿을 고쳤다면 다시 만든다. 오래된 파일이면 `tests/test_demo.py`와 `tests/test_demo_sound.py`가 알려 준다. 평가 답변 영상은 `tests/test_evaluation.py`가 확인한다.

```bash
python3 -m demo.player.build_player     # player/index.html
python3 -m demo.video.build_film        # video/index.html
python3 -m demo.video.narration         # video/voice/ (나레이션 대본을 고쳤을 때만. supertonic, ffmpeg 필요)
python3 -m demo.video.sound             # video/walkthrough.m4a (장면, 효과음, 대본을 고쳤을 때. numpy, Playwright, ffmpeg 필요)
python3 -m demo.video.record_film       # video/walkthrough.mp4 (내 컴퓨터에서 확인할 때만. Playwright, ffmpeg 필요)
python3 -m demo.evaluation.fetch_facts      # evaluation/facts.json (gh 로그인 필요)
python3 -m demo.evaluation.voice            # evaluation/voice/ (읽는 말을 고쳤을 때만. supertonic, ffmpeg 필요)
python3 -m demo.evaluation.build_evaluation # evaluation/의 stage.html, index.html, chapters.json
python3 -m demo.evaluation.record_evaluation # evaluation/evaluation.mp4 (내 컴퓨터에서 확인할 때만. Playwright, numpy, ffmpeg 필요)
python3 -m demo.fetch_github            # github.json (gh 로그인 필요)
```
