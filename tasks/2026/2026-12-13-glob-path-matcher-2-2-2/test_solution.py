import unittest
from solution import match_glob

class TestGlobMatcher(unittest.TestCase):

    def test_star_within_component(self):
        self.assertTrue(match_glob('*.py', 'test.py'))
        self.assertFalse(match_glob('*.py', 'test.txt'))
        self.assertFalse(match_glob('*.py', 'dir/test.py'))  # star does not cross slash

    def test_question_mark(self):
        self.assertTrue(match_glob('file?.txt', 'file1.txt'))
        self.assertFalse(match_glob('file?.txt', 'file10.txt'))
        self.assertEqual(match_glob('file?.txt', 'file.txt'), False)

    def test_character_class(self):
        self.assertTrue(match_glob('file[0-9].txt', 'file5.txt'))
        self.assertFalse(match_glob('file[0-9].txt', 'filea.txt'))
        self.assertTrue(match_glob('file[!0-9].txt', 'filea.txt'))

    def test_double_star_recursive(self):
        self.assertTrue(match_glob('**/*.py', 'a/b/c.py'))
        self.assertTrue(match_glob('**/*.py', 'c.py'))  # ** can match zero components
        self.assertTrue(match_glob('a/**/b', 'a/b'))
        self.assertTrue(match_glob('a/**/b', 'a/x/y/b'))
        self.assertFalse(match_glob('a/**/b', 'a/x/c'))

    def test_empty_pattern_and_path(self):
        self.assertTrue(match_glob('', ''))
        self.assertFalse(match_glob('', 'a'))
        self.assertTrue(match_glob('**', ''))
        self.assertTrue(match_glob('**', 'a/b'))

if __name__ == '__main__':
    unittest.main()
