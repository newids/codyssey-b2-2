import unittest

from tools.commit_lint import check_message


class TestCheckMessage(unittest.TestCase):
    def test_accepts_conventional_message(self):
        self.assertEqual(check_message("feat: add clamp function to math utils"), [])

    def test_accepts_scope(self):
        self.assertEqual(check_message("docs(contributing): add review rules"), [])

    def test_rejects_missing_type(self):
        self.assertTrue(check_message("add clamp function"))

    def test_rejects_unknown_type(self):
        self.assertTrue(check_message("feature: add clamp function"))

    def test_rejects_meaningless_words(self):
        for message in ["update", "fix", "wip", "final", "temp"]:
            with self.subTest(message=message):
                self.assertTrue(check_message(message))

    def test_rejects_vague_subject_after_type(self):
        for message in ["fix: bug fix", "docs: edit file", "feat: update", "chore: wip"]:
            with self.subTest(message=message):
                self.assertTrue(check_message(message))

    def test_rejects_single_word_subject(self):
        self.assertTrue(check_message("feat: clamp"))

    def test_allows_git_generated_merge_and_revert(self):
        self.assertEqual(check_message("Merge pull request #8 from team/feature/member1-string-utils"), [])
        self.assertEqual(check_message('Revert "feat: add date utils"'), [])

    def test_ignores_comment_lines_and_body(self):
        message = "fix: handle empty list in average\n\nbody text\n# comment"
        self.assertEqual(check_message(message), [])

    def test_rejects_empty_message(self):
        self.assertTrue(check_message("\n# only comment\n"))


if __name__ == "__main__":
    unittest.main()
