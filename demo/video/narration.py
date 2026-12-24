"""모션 그래픽의 한국어 나레이션 대본과 음성 생성기.

    python3 -m demo.video.narration      # demo/video/voice/를 다시 만든다 (pip install supertonic, ffmpeg 필요)

음성은 공개 모델 Supertonic 3(OpenRAIL-M)으로 만든 AI 음성이다. 처음 실행할 때 모델(약 400MB)을 받는다.
만든 음성은 저장소에 두므로 대본을 고칠 때만 다시 실행한다. 고친 문장만 새로 만든다.
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
VOICE_DIR = HERE / "voice"
MANIFEST = VOICE_DIR / "clips.json"
VOICE = "F1"
SPEED = 1.08
STEPS = 10
MIN_GAP = 0.15  # 문장 사이에 두는 최소 간격(초)

# (장면, 장면 안에서 시작하는 시각, 읽을 문장). 영어와 숫자는 소리 나는 대로 적는다.
SCRIPT = (
    ("소개", 0.5, "세 사람이 저장소 하나를, 각자 고칩니다."),
    ("소개", 4.9, "규칙을 먼저 정하고, 모든 변경을 피알로 모았습니다."),
    ("역할", 0.3, "먼저 할 일을 나눴습니다."),
    ("역할", 2.0, "팀장은 저장소를 보호하고, 폴더 이름을 바꿉니다."),
    ("역할", 5.3, "팀원 일번은 두 번째 충돌을 풀고,"),
    ("역할", 7.9, "팀원 이번은 첫 번째 충돌을 풉니다."),
    ("충돌 #1", 0.4, "두 사람이 같은 규칙을 각자 고쳤습니다."),
    ("충돌 #1", 3.5, "합치는 순간 깃이 멈추고, 두 내용을 모두 남깁니다."),
    ("충돌 #1", 7.1, "그래서 서로의 의도를 먼저 묻습니다."),
    ("충돌 #1", 9.2, "형식은 하나로 정하고, 이슈는 본문에서 잇습니다."),
    ("리뷰", 0.4, "최신 메인에서, 작업할 브랜치를 만듭니다."),
    ("리뷰", 3.5, "이슈와 피알을 잇습니다."),
    ("리뷰", 5.3, "팀원이 빠진 검증을 찾았습니다."),
    ("리뷰", 7.5, "팀장은 새 커밋으로 고치고, 해시로 답합니다."),
    ("리뷰", 10.4, "다른 사람이 승인해야 합칠 수 있습니다."),
    ("이름 변경", 0.4, "팀장이 폴더 이름을 바꿉니다."),
    ("이름 변경", 3.5, "그때까지 만든 세 모듈과 테스트가, 모두 새 이름을 씁니다."),
    ("충돌 #2", 0.3, "팀원 일번은 옛 폴더에 새 함수를 넣었습니다."),
    ("충돌 #2", 3.6, "임포트 한 줄에서, 경로와 함수 이름이 부딪힙니다."),
    ("충돌 #2", 6.9, "한쪽만 고르면 테스트가 깨집니다."),
    ("충돌 #2", 9.0, "새 경로와 새 함수를, 한 줄에 합쳤습니다."),
    ("되돌리기", 0.4, "어멘드는 마지막 커밋의 오타를 고칩니다."),
    ("되돌리기", 3.1, "해시가 바뀌므로, 푸시하기 전에만 씁니다."),
    ("되돌리기", 5.7, "소프트 리셋은 커밋만 취소하고, 코드는 남깁니다."),
    ("되돌리기", 8.9, "잘못 넣은 파일을 빼고 다시 커밋합니다."),
    ("되돌리기", 11.3, "스태시는 하던 작업을 잠시 치워 둡니다."),
    ("되돌리기", 14.5, "리뷰를 마치고 그대로 꺼냅니다."),
    ("되돌리기", 16.7, "리버트는 이미 공유한 커밋을 지우지 않습니다."),
    ("되돌리기", 19.5, "취소하는 새 커밋을, 피알로 합칩니다."),
    ("둘러보기", 0.5, "병합한 피알을 처음부터 따라가 봅니다."),
    ("둘러보기", 3.5, "세 사람의 작업이, 번갈아 메인으로 들어옵니다."),
    ("둘러보기", 8.9, "피알 열네 개가 모두 한 줄에 모였습니다."),
    ("테스트", 0.5, "메인은 항상 테스트가 통과하는 상태로 둡니다."),
    ("테스트", 4.8, "테스트 마흔두 개가 모두 통과합니다."),
    ("요약", 0.5, "세 사람은 작업을 나누고,"),
    ("요약", 3.3, "서로의 변경을 검토하고,"),
    ("요약", 6.3, "피알로만 합쳤습니다."),
    ("완성", 4.5, "세 사람이 함께 지킨 메인입니다."),
)


def load_clips() -> list:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))["clips"]


def save_clips(clips: list) -> None:
    MANIFEST.write_text(json.dumps({"model": "supertonic-3", "clips": clips}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def timeline(starts: dict) -> list:
    """장면별 시작 시각을 받아 [(절대 시각, 음성 정보), ...]를 돌려준다. 말이 겹치면 오류를 낸다."""
    clips = load_clips()
    if [clip["text"] for clip in clips] != [text for _, _, text in SCRIPT]:
        raise ValueError("대본과 음성이 다릅니다. python3 -m demo.video.narration 을 다시 실행하세요.")
    placed = [(starts[scene] + at, clip) for (scene, at, _), clip in zip(SCRIPT, clips)]
    for (start, clip), (following, _) in zip(placed, placed[1:]):
        short = start + clip["seconds"] + MIN_GAP - following
        if short > 0:
            raise ValueError(f"나레이션이 겹칩니다({short:.2f}초 부족): {clip['text']}")
    return placed


def trim(wav, rate: int):
    """앞뒤의 조용한 부분을 잘라 시작 시각이 정확히 맞게 한다."""
    import numpy as np
    loud = np.flatnonzero(np.abs(wav) > 0.01 * np.abs(wav).max())
    return wav[max(0, loud[0] - rate // 50):loud[-1] + rate // 12]


def synthesize(tts, style, text: str, path: pathlib.Path) -> float:
    import numpy as np
    import soundfile
    wav, _ = tts.synthesize(text, voice_style=style, lang="ko", total_steps=STEPS, speed=SPEED)
    wav = trim(np.squeeze(wav), tts.sample_rate)
    with tempfile.TemporaryDirectory() as folder:
        source = pathlib.Path(folder, "clip.wav")
        soundfile.write(source, wav, tts.sample_rate)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(source), "-ac", "1", "-c:a", "libopus",
                        "-b:a", "48k", str(path)], check=True)
    return round(len(wav) / tts.sample_rate, 3)


def main() -> int:
    from supertonic import TTS
    tts = TTS(model_dir=os.environ.get("SUPERTONIC_MODEL_DIR"))
    style = tts.get_voice_style(VOICE)
    VOICE_DIR.mkdir(exist_ok=True)
    made = {clip["text"]: clip for clip in load_clips()} if MANIFEST.exists() else {}
    sounds = {clip["file"]: (VOICE_DIR / clip["file"]).read_bytes() for clip in made.values()}
    clips = []
    for number, (_, _, text) in enumerate(SCRIPT, 1):
        clip = {"file": f"{number:02d}.ogg", "text": text, "voice": VOICE, "speed": SPEED}
        old = made.get(text)
        if old and (old["voice"], old["speed"]) == (VOICE, SPEED):  # 순서만 바뀐 문장은 옮겨 쓴다
            (VOICE_DIR / clip["file"]).write_bytes(sounds[old["file"]])
            clips.append({**clip, "seconds": old["seconds"]})
        else:
            clips.append({**clip, "seconds": synthesize(tts, style, text, VOICE_DIR / clip["file"])})
    save_clips(clips)
    print(f"{VOICE_DIR}: {len(clips)}개, {sum(clip['seconds'] for clip in clips):.1f}초")
    return 0


if __name__ == "__main__":
    sys.exit(main())
