"""평가 답변 영상 생성기.

    python3 -m demo.evaluation.build_evaluation      # stage.html(녹화할 화면), index.html(플레이어), chapters.json을 다시 만든다

질문은 평가 항목 원본에서, 답변은 answers.py에서, 화면의 값은 evidence.py에서 읽는다. 장면의 길이는 나레이션 길이로 정한다.
"""
import html
import json
import pathlib
import re
import sys

from demo.evaluation import answers, evidence, voice

HERE = pathlib.Path(__file__).resolve().parent
SPEC = HERE.parent.parent / "mission" / "spec" / "B2-2-evaluation.md"
ENGINE = HERE.parent / "video" / "film_engine.js"
SCENES = ("frame.js", "part1.js", "part2.js", "part3.js", "part4.js", "stage.js")
STAGE, PLAYER, CHAPTERS = HERE / "stage.html", HERE / "index.html", HERE / "chapters.json"

SPEAK_AT, GAP, TAIL = 0.45, 0.5, 1.5  # 카드가 뜬 뒤 말하기까지, 문장 사이, 마지막 문장 뒤(초)
READ_BASE, READ_SPEED = 1.2, 15  # 질문 카드를 읽을 시간: 1.2초 + 글자 수 / 15
WIPE = 0.6  # 질문 카드가 걷히는 시간. 답변은 카드가 다 걷힌 뒤에 나타난다
SETTLE = 0.3


def plain(line: str) -> str:
    """마크다운 링크와 이스케이프를 벗겨 화면에 보일 글자만 남긴다."""
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line)
    return re.sub(r"\\([<>#*_])", r"\1", html.unescape(text)).strip()


def read_questions() -> dict:
    """평가 항목 원본의 질문을 {'1-1': 문장, ...}으로 읽는다."""
    found, group, order = {}, "", 0
    for line in SPEC.read_text(encoding="utf-8").splitlines():
        title = re.match(r"\*\*항목 (\d+)\*\*", line)
        if title:
            group, order = title.group(1), 0
        elif line.startswith("- "):
            order += 1
            found[f"{group}-{order}"] = plain(line[2:])
    return found


def lay_out(lines: tuple, first: float, clips: dict) -> tuple:
    """문장을 겹치지 않게 차례로 놓는다. [(시작 시각, 읽는 말), ...]와 끝난 시각을 돌려준다."""
    placed, at = [], first
    for spoken in lines:
        placed.append((round(at, 3), spoken))
        at += clips[spoken]["seconds"] + GAP
    return placed, round(at - GAP, 3)


def make_scene(item: tuple, question: str, values: dict, clips: dict) -> dict:
    name_id, name, asked, lines, basis = item
    heard, ended = lay_out((asked,), SPEAK_AT, clips)
    card = round(max(ended + 0.5, READ_BASE + len(question) / READ_SPEED), 3)
    said, last = lay_out(tuple(spoken for _, spoken in lines), card + WIPE + SETTLE, clips)
    return {"id": name_id, "name": name, "group": answers.GROUPS[name_id[0]], "question": question, "card": card, "dur": round(last + TAIL, 3),
            "lines": [[at, caption.format(**values)] for (at, _), (caption, _) in zip(said, lines)], "voice": heard + said, "basis": list(basis)}


def make_edge(name_id: str, name: str, lines: list, first: float, tail: float, values: dict, clips: dict) -> dict:
    """질문이 없는 시작과 끝 장면"""
    said, last = lay_out(tuple(spoken for _, spoken in lines), first, clips)
    return {"id": name_id, "name": name, "group": "", "question": "", "card": 0, "dur": round(last + tail, 3),
            "lines": [[at, caption.format(**values)] for (at, _), (caption, _) in zip(said, lines)], "voice": said, "basis": []}


def build() -> dict:
    questions = read_questions()
    if list(questions) != [item[0] for item in answers.ITEMS]:
        raise ValueError("평가 항목 원본과 answers.py의 항목이 다릅니다.")
    clips, data = voice.load(), evidence.collect()
    values = evidence.numbers(data, len(questions))
    scenes = [make_edge("intro", "시작", answers.INTRO, 2.2, 1.2, values, clips),
              *(make_scene(item, questions[item[0]], values, clips) for item in answers.ITEMS),
              make_edge("outro", "마무리", answers.OUTRO, 0.8, 3.6, values, clips)]
    starts = [round(sum(scene["dur"] for scene in scenes[:i]), 3) for i in range(len(scenes))]
    return {"scenes": [{**scene, "start": start} for scene, start in zip(scenes, starts)], "data": data, "wipe": WIPE}


def to_json(value) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def render_stage(film: dict) -> str:
    code = "\n".join([ENGINE.read_text(encoding="utf-8"), *((HERE / name).read_text(encoding="utf-8") for name in SCENES)])
    page = (HERE / "stage_template.html").read_text(encoding="utf-8")
    return page.replace("/*DATA*/null", to_json(film)).replace("/*CODE*/", code)


def render_player(film: dict) -> str:
    fields = ("id", "name", "group", "question", "start", "lines", "basis")
    scenes = [{key: scene[key] for key in fields} for scene in film["scenes"]]
    return (HERE / "template.html").read_text(encoding="utf-8").replace("/*DATA*/null", to_json(scenes))


def render_chapters(film: dict) -> str:
    rows = [{"id": scene["id"], "name": scene["name"], "start": scene["start"]} for scene in film["scenes"]]
    return "[\n" + ",\n".join(" " + json.dumps(row, ensure_ascii=False) for row in rows) + "\n]\n"


def main() -> int:
    film = build()
    for path, text in ((STAGE, render_stage(film)), (PLAYER, render_player(film)), (CHAPTERS, render_chapters(film))):
        path.write_text(text, encoding="utf-8")
    last = film["scenes"][-1]
    print(f"질문 {len(film['scenes']) - 2}개, 길이 {last['start'] + last['dur']:.1f}초")
    return 0


if __name__ == "__main__":
    sys.exit(main())
