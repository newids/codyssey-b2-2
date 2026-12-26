"""평가 답변 영상(demo/evaluation)의 질문, 답변, 소리, 화면이 원본과 맞는지 확인한다."""
import functools
import html
import json
import pathlib
import re
import unittest
from unittest import mock

from demo.evaluation import answers, build_evaluation as builder, evidence, voice

try:
    import numpy as np

    from demo.evaluation import sound
except ImportError:  # 소리를 만들 때만 쓰는 패키지다
    np = sound = None
try:
    from playwright.sync_api import Error as BrowserError, sync_playwright
except ImportError:  # 녹화할 때만 쓰는 패키지다
    BrowserError = sync_playwright = None

ROOT = pathlib.Path(__file__).resolve().parent.parent
NUMERALS = {1: ("한", "하나"), 2: ("두", "둘"), 3: ("세", "셋"), 4: ("네", "넷"), 5: ("다섯",), 6: ("여섯",), 8: ("여덟",), 13: ("열세",), 14: ("열네",),
            16: ("열여섯",), 22: ("스물두",), 42: ("마흔두",)}
film = functools.lru_cache(builder.build)


def questions():
    return [scene for scene in film()["scenes"] if scene["question"]]


class QuestionTest(unittest.TestCase):
    def test_every_question_in_the_spec_is_answered_in_order(self):
        lines = [line for line in builder.SPEC.read_text(encoding="utf-8").splitlines() if line.startswith("- ")]
        self.assertEqual(len(lines), 22)
        self.assertEqual([scene["id"] for scene in questions()], [f"{g}-{n}" for g, count in ((1, 8), (2, 5), (3, 5), (4, 4)) for n in range(1, count + 1)])

    def test_question_wording_equals_the_spec(self):
        """링크 주소와 이스케이프(\\, &lt;)만 빼고 한 글자도 다르지 않아야 한다."""
        spec = [html.unescape(re.sub(r"\]\([^)]*\)", "", line[2:]).replace("[", "").replace("\\", "")).strip()
                for line in builder.SPEC.read_text(encoding="utf-8").splitlines() if line.startswith("- ")]
        self.assertEqual([scene["question"] for scene in questions()], spec)

    def test_missing_answer_is_rejected(self):
        with mock.patch.object(answers, "ITEMS", answers.ITEMS[1:]), self.assertRaisesRegex(ValueError, "항목이 다릅니다"):
            builder.build()

    def test_basis_files_exist(self):
        for scene in questions():
            with self.subTest(scene["id"]):
                self.assertTrue(scene["basis"])
                self.assertEqual([path for path in scene["basis"] if not (ROOT / path).exists()], [])


class AnswerTest(unittest.TestCase):
    def test_numbers_in_captions_are_spoken_too(self):
        values = evidence.numbers(evidence.collect(), len(questions()))
        for _, _, _, lines, _ in (*answers.ITEMS, ("", "", "", (*answers.INTRO, *answers.OUTRO), ())):
            for caption, spoken in lines:
                for key in re.findall(r"\{(\w+)\}", caption):
                    with self.subTest(caption=caption, key=key):
                        words = (str(values[key]), *NUMERALS.get(values[key], ())) if isinstance(values[key], int) else (str(values[key]),)
                        self.assertTrue(any(word in spoken for word in words), spoken)

    def test_lines_are_shown_long_enough_to_read(self):
        for scene in film()["scenes"]:
            ends = [at for at, _ in scene["lines"][1:]] + [scene["dur"]]
            for (at, caption), end in zip(scene["lines"], ends):
                with self.subTest(scene=scene["id"], caption=caption):
                    self.assertGreaterEqual(end - at, max(1.8, len(caption) / 15))

    def test_answer_starts_after_the_question_card_is_gone(self):
        for scene in questions():
            self.assertGreater(scene["lines"][0][0], scene["card"] + film()["wipe"])


class VoiceTest(unittest.TestCase):
    def test_changed_script_without_new_voice_is_rejected(self):
        name_id, name, asked, lines, basis = answers.ITEMS[0]
        changed = ((name_id, name, asked + " 바뀐 말", lines, basis), *answers.ITEMS[1:])
        with mock.patch.object(answers, "ITEMS", changed), self.assertRaises(ValueError):
            voice.load()

    def test_clip_files_match_the_list(self):
        files = {path.name for path in voice.VOICE_DIR.glob("*.ogg") if path.stat().st_size}
        self.assertEqual(files, {clip["file"] for clip in voice.load().values()})

    def test_narration_does_not_overlap(self):
        clips = voice.load()
        for scene in film()["scenes"]:
            ends = [at for at, _ in scene["voice"][1:]] + [scene["dur"]]
            for (at, text), end in zip(scene["voice"], ends):
                self.assertLessEqual(at + clips[text]["seconds"], end, text)


class PageTest(unittest.TestCase):
    def test_pages_are_up_to_date(self):
        for path, make in ((builder.STAGE, builder.render_stage), (builder.PLAYER, builder.render_player), (builder.CHAPTERS, builder.render_chapters)):
            with self.subTest(path.name):
                self.assertTrue(path.read_text(encoding="utf-8") == make(film()), "python3 -m demo.evaluation.build_evaluation 을 다시 실행하세요")

    def test_chapters_cover_every_question(self):
        rows = json.loads(builder.CHAPTERS.read_text(encoding="utf-8"))
        self.assertEqual([row["id"] for row in rows], ["intro", *(scene["id"] for scene in questions()), "outro"])
        self.assertEqual(sorted(row["start"] for row in rows), [row["start"] for row in rows])

    def test_video_is_not_versioned(self):
        self.assertIn("demo/evaluation/*.mp4", (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines())

    def test_video_is_recorded_again_only_when_its_sources_change(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        key = re.search(r"key: evaluation-.*", workflow).group(0)
        shared = {"demo/" + name.replace(".", "/") + ".py" for path in builder.HERE.glob("*.py") for name in re.findall(r"from demo\.(video\.\w+)", path.read_text(encoding="utf-8"))}
        shared |= {f"demo/video/{name}.py" for path in builder.HERE.glob("*.py") for names in re.findall(r"from demo\.video import ([\w, ]+)", path.read_text(encoding="utf-8")) for name in re.findall(r"(\w+)(?: as \w+)?", names) if (ROOT / f"demo/video/{name}.py").exists()}
        self.assertTrue(shared)
        for source in ("demo/evaluation/stage.html", "demo/evaluation/*.py", "demo/evaluation/voice/**", *sorted(shared)):
            self.assertIn(f"'{source}'", key)

    def test_no_one_sided_edge_strips(self):
        self.assertNotRegex((builder.HERE / "template.html").read_text(encoding="utf-8"), r"border-(left|top)|inset|::(before|after)")


@unittest.skipIf(np is None, "numpy가 없으면 소리 합성은 확인하지 않는다")
class SoundTest(unittest.TestCase):
    def test_every_scene_has_a_music_mix(self):
        self.assertEqual({sound.mix_key(scene) for scene in film()["scenes"]}, set(sound.MIX))

    def test_music_loops_without_a_jump(self):
        for name, loop in sound.make_loops(np.random.default_rng(1)).items():
            with self.subTest(name):
                self.assertTrue(np.isfinite(loop).all())
                self.assertLess(np.abs(loop[:, 0] - loop[:, -1]).max(), 0.05)

    def test_voice_follows_the_scenes(self):
        placed = sound.place_voice(film())
        self.assertEqual(len(placed), sum(len(scene["voice"]) for scene in film()["scenes"]))
        self.assertEqual(sorted(at for at, _ in placed), [at for at, _ in placed])


@unittest.skipIf(sync_playwright is None, "Playwright가 없으면 화면은 확인하지 않는다")
class StageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.addClassCleanup(cls.playwright.stop)
        try:
            browser = cls.playwright.chromium.launch()
        except BrowserError as error:
            raise unittest.SkipTest("Chromium이 없으면 화면은 확인하지 않는다") from error
        cls.addClassCleanup(browser.close)
        cls.page = browser.new_page()
        cls.page.goto(builder.STAGE.as_uri())
        cls.page.evaluate("film.ready")

    def test_text_is_never_cut_off_or_overlapping(self):
        times = [round(scene["start"] + end - 0.4, 3) for scene in film()["scenes"] for end in [at for at, _ in scene["lines"][1:]] + [scene["dur"]]]
        source = (builder.HERE / "inspect_stage.js").read_text(encoding="utf-8").split("*/", 1)[1].strip()
        self.assertEqual(self.page.evaluate(f"({source})({json.dumps(times)})"), [])

    def test_every_cue_makes_a_known_sound(self):
        kinds = set(self.page.evaluate("film.cues.map(cue => cue.kind)"))
        self.assertLessEqual(kinds, {"key", "ok", "warn", "blip", "pop", "thud", "drop", "chime", "shimmer", "move", "whoosh"})


if __name__ == "__main__":
    unittest.main()
