"""평가 답변 영상의 나레이션 음성을 만들고 읽는다. 목소리와 만드는 방법은 demo/video/narration.py와 같다.

    python3 -m demo.evaluation.voice      # demo/evaluation/voice/를 다시 만든다 (pip install supertonic, ffmpeg 필요)

파일 이름을 읽는 말에서 정하므로 고친 문장만 새로 만들고, 쓰지 않는 음성은 지운다.
"""
import hashlib
import json
import os
import pathlib
import sys

from demo.evaluation import answers
from demo.video.narration import SPEED, VOICE, synthesize

VOICE_DIR = pathlib.Path(__file__).resolve().parent / "voice"
MANIFEST = VOICE_DIR / "clips.json"


def script() -> list:
    """영상에서 읽는 말을 나오는 순서대로 돌려준다."""
    return [spoken for _, spoken in answers.INTRO] + [text for _, _, asked, lines, _ in answers.ITEMS for text in (asked, *(spoken for _, spoken in lines))] \
        + [spoken for _, spoken in answers.OUTRO]


def file_name(text: str) -> str:
    return hashlib.sha256(f"{VOICE} {SPEED} {text}".encode()).hexdigest()[:12] + ".ogg"


def load() -> dict:
    """{읽는 말: {file, seconds}}. 대본과 음성이 다르면 오류를 낸다."""
    clips = json.loads(MANIFEST.read_text(encoding="utf-8"))["clips"]
    if [(clip["text"], clip["file"]) for clip in clips] != [(text, file_name(text)) for text in script()]:
        raise ValueError("대본과 음성이 다릅니다. python3 -m demo.evaluation.voice 를 다시 실행하세요.")
    return {clip["text"]: clip for clip in clips}


def main() -> int:
    from supertonic import TTS
    VOICE_DIR.mkdir(exist_ok=True)
    made = {clip["file"]: clip["seconds"] for clip in json.loads(MANIFEST.read_text(encoding="utf-8"))["clips"]} if MANIFEST.exists() else {}
    texts = script()
    todo = [text for text in texts if file_name(text) not in made or not (VOICE_DIR / file_name(text)).exists()]
    if todo:
        tts = TTS(model_dir=os.environ.get("SUPERTONIC_MODEL_DIR"))
        style = tts.get_voice_style(VOICE)
        made = {**made, **{file_name(text): synthesize(tts, style, text, VOICE_DIR / file_name(text)) for text in todo}}
    clips = [{"file": file_name(text), "text": text, "seconds": made[file_name(text)]} for text in texts]
    MANIFEST.write_text(json.dumps({"model": "supertonic-3", "voice": VOICE, "speed": SPEED, "clips": clips}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for path in VOICE_DIR.glob("*.ogg"):
        if path.name not in {clip["file"] for clip in clips}:
            path.unlink()
    print(f"{VOICE_DIR}: {len(clips)}개(새로 {len(todo)}개), {sum(clip['seconds'] for clip in clips):.1f}초")
    return 0


if __name__ == "__main__":
    sys.exit(main())
