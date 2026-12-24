import unittest
from solution import glob_match

class GlobMatchTests(unittest.TestCase):

    def test_single_star_within_segment(self):
        self.assertTrue(glob_match('foo/bar/baz.txt', 'foo/*/baz.txt'))
        self.assertFalse(glob_match('foo/bar/qux/baz.txt', 'foo/*/baz.txt'))
        self.assertTrue(glob_match('foo/abc.txt', 'foo/*.txt'))
        self.assertFalse(glob_match('foo/bar/baz.txt', 'foo/*.txt'))

    def test_question_mark(self):
        self.assertTrue(glob_match('foo/a.txt', 'foo/?.txt'))
        self.assertFalse(glob_match('foo/ab.txt', 'foo/?.txt'))
        self.assertFalse(glob_match('foo/a.txt', 'foo/??.txt'))

    def test_double_star(self):
        self.assertTrue(glob_match('foo/bar/baz.txt', 'foo/**/baz.txt'))
        self.assertTrue(glob_match('foo/baz.txt', 'foo/**/baz.txt'))
        self.assertTrue(glob_match('foo/a/b/c/baz.txt', 'foo/**/baz.txt'))
        self.assertFalse(glob_match('foo/bar/baz.txt', 'foo/**/qux.txt'))

    def test_trailing_slash_and_empty(self):
        self.assertTrue(glob_match('', ''))
        self.assertTrue(glob_match('foo', '*'))
        self.assertTrue(glob_match('', '**'))
        self.assertFalse(glob_match('foo', 'foo/'))
        self.assertFalse(glob_match('foo/', 'foo'))
        self.assertTrue(glob_match('foo/', 'foo/'))

    def test_literal_matching(self):
        self.assertTrue(glob_match('foo/bar', 'foo/bar'))
        self.assertFalse(glob_match('foo/bar', 'foo/baz'))

if __name__ == '__main__':
    unittest.main()
