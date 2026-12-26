"""시연 재생기와 모션 그래픽이 실제 스크립트, 문서, 기록과 같은 내용인지 확인한다."""
import os
import pathlib
import re
import subprocess
import tempfile
import unittest
from unittest import mock

from demo import trace
from demo.player import build_player
from demo.player.script_text import CUES
from demo.video import build_film

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).resolve().parent.parent


def setUpModule():
    global PLAYER
    PLAYER = build_player.build()


def is_shallow():
    """영상 데이터는 병합 기록을 모두 읽으므로 얕은 복제본에서는 만들 수 없다."""
    return subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=ROOT, capture_output=True, text=True).stdout.strip() != "false"


def frame(key):
    return next(item for item in PLAYER["frames"] if item["key"] == key)


class PlayerTest(unittest.TestCase):
    def test_follows_the_six_parts_of_the_demo_script(self):
        script = (ROOT / "mission/prep/demo-script.md").read_text(encoding="utf-8")
        parts = re.findall(r"^\| (\d) \| \d분 \|", script, re.M)
        self.assertEqual([str(chapter["n"]) for chapter in PLAYER["chapters"]], parts)

    def test_amend_replaces_the_commit_instead_of_adding_one(self):
        index = PLAYER["frames"].index(frame("amend"))
        before, after = (PLAYER["frames"][i]["graph"]["commits"] for i in (index - 1, index))
        self.assertEqual(len(before), len(after))
        self.assertNotEqual(before[-1]["id"], after[-1]["id"])

    def test_reset_soft_keeps_changes_in_the_stage(self):
        self.assertEqual(frame("reset")["tree"]["stage"], ["M README.md", "A string_utils.py"])

    def test_revert_keeps_the_original_commit(self):
        subjects = [commit["subject"] for commit in frame("revert")["graph"]["commits"]]
        self.assertEqual(subjects[-2:], ["feat: change date format to day first", 'Revert "feat: change date format to day first"'])

    def test_stash_moves_work_out_and_back(self):
        self.assertEqual((frame("stash")["tree"]["stage"], len(frame("stash")["tree"]["stash"])), ([], 1))
        self.assertEqual((frame("pop")["tree"]["stage"], frame("pop")["tree"]["stash"]), (["A list_utils.py"], []))

    def test_conflict_shows_markers_until_resolved(self):
        self.assertIn("<<<<<<< HEAD", frame("markers2")["file"]["text"])
        self.assertTrue(frame("markers2")["graph"]["merging"])
        self.assertNotIn("<<<<<<<", frame("resolve2")["file"]["text"])

    def test_every_evaluation_question_points_to_a_step(self):
        self.assertEqual(len(PLAYER["questions"]), 22)
        self.assertTrue(all(0 <= q["to"] < len(PLAYER["frames"]) for q in PLAYER["questions"]))

    def test_mismatched_explanations_are_rejected(self):
        with mock.patch.dict(CUES, {"demo_conflict": CUES["demo_conflict"][:-1]}):
            with self.assertRaises(ValueError):
                build_player.script_frames("demo_conflict", [], "file")

    def test_changed_commands_are_rejected(self):
        needle, *rest = CUES["demo_branch_pointer"][0]
        with mock.patch.dict(CUES, {"demo_branch_pointer": [("git clone", *rest), *CUES["demo_branch_pointer"][1:]]}):
            with self.assertRaisesRegex(ValueError, "git clone"):
                build_player.script_frames("demo_branch_pointer", trace.trace("demo_branch_pointer"), "ptr")

    def test_speakers_follow_the_demo_script(self):
        expected = {"team": "leader", "head": "member1", "markers": "member2", "markers2": "member1", "amend": "leader",
                    "reset": "member1", "stash": "member2", "revert": "member2", "tests": "member1"}
        self.assertEqual({key: frame(key)["speaker"] for key in expected}, expected)

    def test_replay_tells_how_the_real_conflict_was_resolved(self):
        self.assertIn("이슈 번호는 PR 본문의 Closes", frame("resolve")["say"])

    def test_replay_never_touches_the_repository_named_by_git_dir(self):
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run(["git", "init", "-q", folder], check=True, env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
            with mock.patch.dict(os.environ, {"GIT_DIR": f"{folder}/.git", "GIT_WORK_TREE": folder}):
                trace.trace("demo_branch_pointer")
            refs = pathlib.Path(folder, ".git/refs/heads")
            self.assertEqual(list(refs.iterdir()), [])

    def test_page_is_up_to_date(self):
        self.assertTrue(build_player.TARGET.read_text(encoding="utf-8") == build_player.render(PLAYER), "python3 -m demo.player.build_player 를 다시 실행하세요")


@unittest.skipIf(is_shallow(), "얕은 복제본이라 병합 기록이 없습니다")
class FilmTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        global FILM
        FILM = build_film.build()

    def test_new_pull_requests_do_not_break_the_film(self):
        github = build_player.load_github()
        extra = {**github["prs"][-1], "number": 999, "merged_at": "2099-01-01T00:00:00Z"}
        with mock.patch.object(build_film, "load_github", return_value={**github, "prs": [*github["prs"], extra]}):
            self.assertEqual(build_film.build()["prs"], FILM["prs"])

    def test_rename_scene_shows_only_modules_that_existed(self):
        shots = (ROOT / "demo/video/film_shots.js").read_text(encoding="utf-8")
        shown = set(re.findall(r"\['(\w+_utils)'", re.search(r"SPOTS=\[(.*?)\]\],?", shots).group(0)))
        files = subprocess.run(["git", "ls-tree", "--name-only", "606ac56", "src/toolkit/"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        self.assertEqual(shown, set(re.findall(r"(\w+_utils)\.py", files)))

    def test_pull_requests_match_git_history(self):
        log = subprocess.run(["git", "log", "--first-parent", "--reverse", "--format=%h %s", f"{build_film.FIRST_TEAM_MERGE}..{FILM['prs'][-1]['commit']}"],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout
        found = [(line[:7], int(re.search(r"#(\d+)", line).group(1))) for line in log.splitlines()]
        self.assertEqual([(pr["commit"], pr["n"]) for pr in FILM["prs"]], found)

    def test_shown_hashes_exist_in_history(self):
        shots = (ROOT / "demo/video/film_shots.js").read_text(encoding="utf-8")
        for sha in ("0e5a92e", "323d5c6", "877755c", "35c474e", "d06eb56"):
            with self.subTest(sha=sha):
                self.assertIn(sha, shots)
                self.assertEqual(subprocess.run(["git", "cat-file", "-e", sha], cwd=ROOT, capture_output=True).returncode, 0)

    def test_resolved_import_keeps_both_changes(self):
        self.assertIn("src.toolkit", FILM["conflicts"][1]["result"])
        self.assertIn("snake_case", FILM["conflicts"][1]["result"])

    def test_page_is_up_to_date(self):
        self.assertTrue(build_film.TARGET.read_text(encoding="utf-8") == build_film.render(FILM), "python3 -m demo.video.build_film 을 다시 실행하세요")


class LinkTest(unittest.TestCase):
    def test_pages_link_to_each_other_and_to_the_repository(self):
        for page, *others in ((build_player.TARGET, "../video/index.html", "../evaluation/index.html"), (build_film.TARGET, "../player/index.html", "../evaluation/index.html"),
                              (ROOT / "demo/evaluation/index.html", "../player/index.html", "../video/index.html")):
            with self.subTest(page=page.parent.name):
                links = re.findall(r'<a [^>]*href="([^"]+)"', page.read_text(encoding="utf-8").split("<script>")[0])
                self.assertEqual(links, [*others, "https://github.com/newids/codyssey-b2-2"])
                self.assertTrue(all((page.parent / other).resolve().is_file() for other in others))


@unittest.skipUnless(sync_playwright, "Playwright가 없어 브라우저 확인을 건너뜁니다")
class BrowserTest(unittest.TestCase):
    def errors_after(self, path, script):
        errors = []
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={"width": 1440, "height": 900})
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(path.as_uri() + "#still", wait_until="domcontentloaded")
            result = page.evaluate(script)
            browser.close()
        return errors, result

    def test_player_steps_through_every_frame(self):
        errors, last = self.errors_after(build_player.TARGET, "() => { player.show(0); while (player.index < player.frames.length - 1) player.go(player.index + 1); return player.index }")
        self.assertEqual((errors, last), ([], len(PLAYER["frames"]) - 1))

    def test_film_draws_every_scene(self):
        errors, count = self.errors_after(build_film.TARGET, "() => { for (let t = 0; t < film.duration; t += 0.5) film.render(t); return film.scenes.length }")
        self.assertEqual((errors, count), ([], 11))


if __name__ == "__main__":
    unittest.main()
