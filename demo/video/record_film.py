"""index.html을 영상(walkthrough.mp4)으로 녹화하고 walkthrough.m4a의 소리를 입힌다. Playwright(Chromium)와 ffmpeg가 필요하다.

    python3 -m demo.video.record_film            # 화면과 소리
    python3 -m demo.video.record_film --audio    # 이미 있는 walkthrough.mp4의 소리만 교체

실시간으로 찍지 않고 프레임마다 시각을 지정해 그리므로 끊김이 없다. 구간을 나눠 동시에 녹화한 뒤 이어 붙인다.
"""
import base64
import pathlib
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from typing import Tuple

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
PAGE = (HERE / "index.html").as_uri() + "#still"
TARGET = HERE / "walkthrough.mp4"
SOUND = HERE / "walkthrough.m4a"
FPS = 30
WORKERS = 5
BATCH = 15  # 한 번에 받아 오는 프레임 수
GRAB = """([first, count, fps]) => Array.from({length: count}, (_, i) => {
  film.render((first + i) / fps);
  return document.getElementById('c').toDataURL('image/jpeg', 0.95).split(',')[1];
})"""
COLOR = ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]


def open_page(playwright, address: str = PAGE):
    page = playwright.chromium.launch().new_page()
    page.goto(address)
    page.evaluate("film.ready")
    if not page.evaluate("[...document.fonts].some(f => f.status === 'loaded')"):
        raise RuntimeError("글꼴을 불러오지 못했습니다. 인터넷 연결을 확인하세요.")
    return page


def read_film(address: str = PAGE) -> dict:
    """소리를 만들 때 필요한 장면 시각, 효과음 목록, 길이를 읽는다."""
    with sync_playwright() as playwright:
        page = open_page(playwright, address)
        film = page.evaluate("({duration: film.duration, cues: film.cues, finale: film.finale, scenes: film.scenes.map(({id, name, at, start}) => ({id, name, at, start}))})")
        page.context.browser.close()
    return film


def record(job: Tuple[int, int, str, str]) -> str:
    first, last, path, address = job
    command = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-",
               *COLOR, "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-threads", "2", path]
    encoder = subprocess.Popen(command, stdin=subprocess.PIPE)
    with sync_playwright() as playwright:
        page = open_page(playwright, address)
        for start in range(first, last, BATCH):
            for frame in page.evaluate(GRAB, [start, min(BATCH, last - start), FPS]):
                encoder.stdin.write(base64.b64decode(frame))
        page.context.browser.close()
    encoder.stdin.close()
    if encoder.wait() != 0:
        raise RuntimeError(f"ffmpeg 인코딩에 실패했습니다: {path}")
    return path


def record_picture(total: int, root: pathlib.Path, address: str = PAGE) -> pathlib.Path:
    """구간을 나눠 녹화하고 소리 없는 영상 하나로 이어 붙인다."""
    edges = [total * i // WORKERS for i in range(WORKERS + 1)]
    jobs = [(edges[i], edges[i + 1], str(root / f"{i}.mp4"), address) for i in range(WORKERS)]
    with ProcessPoolExecutor(WORKERS) as pool:
        parts = list(pool.map(record, jobs))
    listing, picture = root / "list.txt", root / "picture.mp4"
    listing.write_text("".join(f"file '{part}'\n" for part in parts), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", str(picture)], check=True)
    return picture


def combine(picture: pathlib.Path, sound: pathlib.Path, target: pathlib.Path) -> None:
    """영상과 소리를 다시 인코딩하지 않고 합쳐 target에 놓는다."""
    with tempfile.TemporaryDirectory() as folder:
        result = pathlib.Path(folder, "result.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(picture), "-i", str(sound), "-map", "0:v", "-map", "1:a",
                        "-c", "copy", "-movflags", "+faststart", str(result)], check=True)
        shutil.move(str(result), target)


def main() -> int:
    if not SOUND.exists():
        sys.exit("walkthrough.m4a가 없습니다. python3 -m demo.video.sound 를 먼저 실행하세요.")
    total = round(read_film()["duration"] * FPS)
    with tempfile.TemporaryDirectory() as folder:
        root = pathlib.Path(folder)
        picture = TARGET if "--audio" in sys.argv[1:] else record_picture(total, root)
        combine(picture, SOUND, TARGET)
    print(f"{TARGET}: {total}프레임, {TARGET.stat().st_size:,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
