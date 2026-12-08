

class TestSnakeCase(unittest.TestCase):
    def test_lowercases_and_joins_with_underscore(self):
        self.assertEqual(snake_case("Hello Git World"), "hello_git_world")

    def test_removes_special_characters(self):
        self.assertEqual(snake_case("  PR #12: Fix!! "), "pr_12_fix")
