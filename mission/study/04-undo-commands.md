# 4. 되돌리기 명령: amend, reset, revert, stash (+ rebase)

과제 목표 5와 보너스에 해당한다. 읽은 뒤 `scripts/demo_troubleshooting.sh`를 실행해 네 가지를 직접 본다.

## 4.1 먼저 알아야 할 세 영역

| 영역 | 설명 | 확인 |
| --- | --- | --- |
| 작업 폴더(working tree) | 지금 편집 중인 파일 | `git status`의 "not staged" |
| 스테이지(index) | 다음 커밋에 들어갈 내용 | `git status`의 "to be committed" |
| 저장소(커밋) | 이미 기록된 히스토리 | `git log` |

되돌리기 명령은 이 셋 중 어디를 바꾸는지, 그리고 **이미 공유된 히스토리를 바꾸는지**로 구분한다.

## 4.2 한눈에 비교

| 명령 | 하는 일 | 히스토리 | 쓰는 때 |
| --- | --- | --- | --- |
| `git commit --amend` | 마지막 커밋을 새 커밋으로 교체 | 바뀜(해시 변경) | push 전, 메시지나 빠뜨린 파일을 고칠 때 |
| `git reset --soft HEAD~1` | 브랜치 포인터를 한 칸 뒤로. 변경은 스테이지에 남음 | 바뀜 | push 전, 커밋을 다시 구성할 때 |
| `git reset --mixed HEAD~1` (기본) | 포인터 뒤로. 변경은 작업 폴더에 남음 | 바뀜 | push 전, 스테이지부터 다시 할 때 |
| `git reset --hard HEAD~1` | 포인터 뒤로. 변경을 지움 | 바뀜 | 변경을 버릴 때. 위험 |
| `git revert <해시>` | 그 커밋의 반대 변경을 담은 **새 커밋** 추가 | 보존 | **이미 push된** 커밋을 취소할 때 |
| `git stash` / `git stash pop` | 커밋하지 않은 변경을 임시로 치워 둠 / 되돌림 | 무관 | 급히 브랜치를 바꿔야 할 때 |

기준은 하나다. **공유된 커밋은 revert, 나만 가진 커밋은 reset이나 amend.**

## 4.3 amend

```bash
git commit -m "chore: set team githb ids"      # 오타
git log --oneline -1                            # b33d074
git commit --amend -m "chore: set team github ids"
git log --oneline -1                            # 794d9ae  ← 해시가 바뀜
```

amend는 커밋을 고치는 것이 아니라 새 커밋으로 바꿔 끼우는 것이다. 이미 push한 커밋에 쓰면 원격과 갈라져 push가 거부되고, 강제 푸시를 해야 한다.

## 4.4 reset

```text
A ← B ← C   (HEAD → feature)
git reset --soft HEAD~1
A ← B       (HEAD → feature)     C의 변경은 스테이지에 남아 있다
```

reset은 브랜치 포인터를 옮기는 명령이다. C는 히스토리에서 빠진다. 세 옵션의 차이는 C의 변경을 어디에 남기느냐다: `--soft`는 스테이지, `--mixed`는 작업 폴더, `--hard`는 어디에도 남기지 않는다.

`--hard`로 지운 커밋도 `git reflog`에 한동안 남는다. `git reflog`에서 해시를 찾아 `git switch -c rescue <해시>`로 살릴 수 있다. 커밋하지 않은 변경은 복구할 수 없다.

## 4.5 revert

```text
A ← B ← C               C가 잘못된 커밋이고 이미 main에 있다
git revert C
A ← B ← C ← C'          C'는 C의 변경을 반대로 적용한 새 커밋이다
```

### 원격에 push된 커밋에 reset이 아니라 revert를 쓰는 이유

- reset은 커밋을 히스토리에서 뺀다. 원격에 반영하려면 강제 푸시가 필요하다.
- 팀원들은 이미 그 커밋을 받아 그 위에서 작업하고 있다. 히스토리가 바뀌면 그들의 브랜치가 어긋나 중복 커밋, 충돌, 작업 유실이 생긴다.
- 우리 `main`은 강제 푸시가 막혀 있어 애초에 불가능하다.
- revert는 커밋을 하나 **더할** 뿐이다. 일반 PR로 처리되고, 무엇을 왜 되돌렸는지도 기록에 남는다.

주의: 병합 커밋을 되돌릴 때는 어느 부모를 기준으로 할지 `-m 1`로 지정한다. 되돌린 변경을 다시 넣으려면 revert 커밋을 revert한다.

## 4.6 stash

```bash
git stash push -u -m "member2: list utils 작성 중"   # -u: 새로 만든 파일도 포함
git stash list
git switch <다른-브랜치>      # 급한 일 처리
git switch <원래-브랜치>
git stash pop                 # 복원하고 목록에서 제거
```

- `-u`가 없으면 Git이 아직 추적하지 않는 새 파일은 보관되지 않는다.
- `pop`에서 충돌이 나면 stash가 지워지지 않는다. 해결한 뒤 `git stash drop`을 실행한다.
- stash는 로컬에만 있다. 오래 둘 작업은 브랜치에 커밋한다.

## 4.7 (보너스) rebase

`git rebase -i <기준>`은 커밋을 기준 위에 **다시 만들어** 쌓는다. 그 과정에서 합치거나(squash, fixup), 메시지를 고치거나(reword), 순서를 바꿀 수 있다.

```text
정리 전                                  정리 후
0b22b03 test: add math utils tests       f835ab5 test: add math utils tests
faf0b60 fix: clarify docstring wording   a4c0fcd feat: add clamp and average to math utils
a0617a4 feat: add clamp and average
```

### 히스토리가 깨끗해지는 이유

자잘한 수정 커밋이 의미 단위로 합쳐지고, 병합 커밋 없이 한 줄로 이어진다. 리뷰어와 미래의 팀원이 읽기 쉽다.

### 협업에서 위험한 이유

커밋을 다시 만들기 때문에 해시가 전부 바뀐다. 손대지 않은 뒤쪽 커밋도 부모가 달라져 해시가 바뀐다. 이미 공유된 브랜치라면 revert 절에서 본 것과 같은 문제가 생긴다.

### 안전 수칙

1. push 전이거나 나만 쓰는 브랜치에서만 한다. `main`과 공유 브랜치에서는 하지 않는다.
2. 리뷰가 시작된 뒤에는 하지 않는다. 코멘트가 가리키던 커밋이 사라진다.
3. 꼭 push해야 하면 팀에 알리고 `--force` 대신 `--force-with-lease`를 쓴다. 그 사이 다른 사람이 올린 커밋이 있으면 거부해 준다.
4. 시작 전 `git branch backup/<이름>`으로 백업한다. 잘못되면 `git rebase --abort`나 `git reflog`로 복구한다.

## 확인 질문

1. `git reset --soft HEAD~1` 직후 `git status`에는 무엇이 보이는가?
2. 팀원이 pull한 커밋을 `reset --hard` 후 강제 푸시하면 그 팀원에게 무슨 일이 생기는가?
3. `git stash`를 했는데 새로 만든 파일이 그대로 남아 있다. 이유는?
4. rebase 후 손대지 않은 커밋의 해시도 바뀌는 이유는?

답은 [quiz.md](quiz.md)에 있다.
