import unittest
from solution import match

class TestPathGlobMatcher(unittest.TestCase):
    def test_star_matches_segment(self):
        self.assertTrue(match("*.py", "main.py"))
        self.assertTrue(match("src/*.py", "src/util.py"))
        self.assertFalse(match("src/*.py", "src/sub/util.py"))

    def test_question_mark_matches_single_char(self):
        self.assertTrue(match("file?.txt", "file1.txt"))
        self.assertFalse(match("file?.txt", "file12.txt"))

    def test_double_star_matches_multiple_dirs(self):
        self.assertTrue(match("**/test.py", "tests/unit/test.py"))
        self.assertTrue(match("**/test.py", "test.py"))
        self.assertFalse(match("**/test.py", "tests/unit/test.txt"))

    def test_double_star_at_start_and_end(self):
        self.assertTrue(match("src/**", "src/main.py"))
        self.assertTrue(match("src/**", "src/util/helper.py"))
        self.assertTrue(match("**", "any/path/here"))

    def test_mixed_pattern(self):
        self.assertTrue(match("src/**/*.py", "src/main.py"))
        self.assertTrue(match("src/**/*.py", "src/utils/helper.py"))
        self.assertFalse(match("src/**/*.py", "src/utils/helper.txt"))

    def test_edge_cases_empty(self):
        self.assertTrue(match("", ""))
        self.assertFalse(match("", "a"))
        self.assertFalse(match("a", ""))
        self.assertTrue(match("**", ""))
        self.assertTrue(match("**", "a/b"))

if __name__ == '__main__':
    unittest.main()
