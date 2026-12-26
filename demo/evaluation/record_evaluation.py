"""stage.html을 평가 답변 영상(evaluation.mp4)으로 녹화한다. Playwright(Chromium), numpy, ffmpeg가 필요하다.

    python3 -m demo.evaluation.record_evaluation            # 화면과 소리
    python3 -m demo.evaluation.record_evaluation --audio    # 이미 있는 evaluation.mp4의 소리만 교체

녹화 방법은 demo/video/record_film.py와 같다. 소리는 음성(voice/)과 효과음 시각을 읽어 이때 만든다.
"""
import pathlib
import sys
import tempfile

from demo.evaluation import build_evaluation, sound
from demo.video import record_film

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "evaluation.mp4"
PAGE = build_evaluation.STAGE.as_uri()


def main() -> int:
    film, shown = build_evaluation.build(), record_film.read_film(PAGE)
    if [(scene["id"], scene["start"]) for scene in film["scenes"]] != [(scene["id"], scene["start"]) for scene in shown["scenes"]]:
        sys.exit("stage.html이 오래됐습니다. python3 -m demo.evaluation.build_evaluation 을 먼저 실행하세요.")
    with tempfile.TemporaryDirectory() as folder:
        root = pathlib.Path(folder)
        sound.write(film, shown["cues"], shown["duration"], str(root / "sound.m4a"))
        total = round(shown["duration"] * record_film.FPS)
        picture = TARGET if "--audio" in sys.argv[1:] else record_film.record_picture(total, root, PAGE)
        record_film.combine(picture, root / "sound.m4a", TARGET)
    print(f"{TARGET}: {total}프레임, {TARGET.stat().st_size:,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
