import unittest

from src.toolkit.string_utils import slugify, snake_case, truncate


class TestSlugify(unittest.TestCase):
    def test_lowercases_and_joins_with_hyphen(self):
        self.assertEqual(slugify("Hello Git World"), "hello-git-world")

    def test_removes_special_characters(self):
        self.assertEqual(slugify("  PR #12: Fix!! "), "pr-12-fix")

    def test_empty_text_returns_empty_string(self):
        self.assertEqual(slugify("   "), "")


class TestTruncate(unittest.TestCase):
    def test_keeps_short_text(self):
        self.assertEqual(truncate("git", 10), "git")

    def test_cuts_long_text_with_suffix(self):
        self.assertEqual(truncate("conflict resolution", 8), "confl...")
        
    def test_raises_when_max_len_shorter_than_suffix(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)

class TestSnakeCase(unittest.TestCase):
    def test_lowercases_and_joins_with_underscore(self):
        self.assertEqual(snake_case("Hello Git World"), "hello_git_world")

    def test_removes_special_characters(self):
        self.assertEqual(snake_case("  PR #12: Fix!! "), "pr_12_fix")
