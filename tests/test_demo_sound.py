"""모션 그래픽의 소리(demo/video/narration.py, sound.py)가 화면과 맞는지 확인한다."""
import pathlib
import re
import unittest

from demo.video import narration

try:
    import numpy as np

    from demo.video import sound
except ImportError:  # 소리를 만들 때만 쓰는 패키지다
    np = sound = None

VIDEO = pathlib.Path(__file__).resolve().parent.parent / "demo" / "video"


def read_scenes():
    """템플릿에서 장면별 (시작 시각, 길이)를 읽는다."""
    found = re.findall(r"name:'([^']+)'.*?\bdur:([\d.]+)", (VIDEO / "film_template.html").read_text(encoding="utf-8").split("const SCENES=[")[1])
    starts = [sum(float(length) for _, length in found[:i]) for i in range(len(found))]
    return {name: (start, float(length)) for (name, length), start in zip(found, starts)}


class NarrationTest(unittest.TestCase):
    def setUp(self):
        self.scenes = read_scenes()
        self.starts = {name: start for name, (start, _) in self.scenes.items()}

    def test_every_scene_has_narration(self):
        self.assertEqual(list(self.scenes), list(dict.fromkeys(scene for scene, _, _ in narration.SCRIPT)))

    def test_clips_match_script_and_do_not_overlap(self):
        self.assertEqual(len(narration.timeline(self.starts)), len(narration.SCRIPT))

    def test_narration_ends_inside_its_scene(self):
        for (scene, at, text), clip in zip(narration.SCRIPT, narration.load_clips()):
            with self.subTest(text=text):
                self.assertLessEqual(at + clip["seconds"], self.scenes[scene][1])

    def test_clip_files_match_the_list(self):
        files = {path.name for path in narration.VOICE_DIR.glob("*.ogg") if path.stat().st_size}
        self.assertEqual(files, {clip["file"] for clip in narration.load_clips()})

    def test_overlapping_narration_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "겹칩니다"):
            narration.timeline(dict.fromkeys(self.starts, 0.0))


@unittest.skipIf(np is None, "numpy가 없으면 소리 합성은 확인하지 않는다")
class SoundTest(unittest.TestCase):
    def test_every_cue_kind_makes_finite_sound(self):
        kinds = {"key", "ok", "warn", "blip", "pop", "thud", "drop", "chime", "shimmer", "move", "whoosh"}
        used = set(re.findall(r"'([a-z]+)'", (VIDEO / "film_cues.js").read_text(encoding="utf-8")))
        self.assertLessEqual(used - {"main"}, kinds)
        for kind in kinds:
            with self.subTest(kind=kind):
                wave = sound.make_effect(kind, 3, np.random.default_rng(1))
                self.assertTrue(np.isfinite(wave).all())
                self.assertTrue(0.05 < np.abs(wave).max() < 1.5)

    def test_unknown_effect_is_rejected(self):
        with self.assertRaises(ValueError):
            sound.make_effect("nope", 0, np.random.default_rng(1))

    def test_music_is_lowered_while_speaking(self):
        gain = sound.duck([(1.0, {"seconds": 1.0})], 4 * sound.RATE, 0.4)
        self.assertAlmostEqual(gain[int(1.5 * sound.RATE)], 0.4)
        self.assertEqual((gain[0], gain[-1]), (1.0, 1.0))

    def test_mix_covers_every_scene(self):
        self.assertEqual(list(sound.MIX), list(read_scenes()))

    def test_sound_file_is_up_to_date(self):
        self.assertTrue(sound.TARGET.stat().st_size)
        self.assertEqual(sound.STAMP.read_text(encoding="utf-8").strip(), sound.digest(), "python3 -m demo.video.sound 를 다시 실행하세요")


if __name__ == "__main__":
    unittest.main()
