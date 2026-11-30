import unittest
from solution import glob_match

class TestGlobMatch(unittest.TestCase):
    def test_literal(self):
        self.assertTrue(glob_match('abc', 'abc'))
        self.assertFalse(glob_match('abc', 'abd'))

    def test_star(self):
        self.assertTrue(glob_match('*', ''))
        self.assertTrue(glob_match('*', 'anything'))
        self.assertTrue(glob_match('a*c', 'abc'))
        self.assertTrue(glob_match('a*c', 'ac'))
        self.assertFalse(glob_match('a*c', 'abz'))

    def test_question(self):
        self.assertTrue(glob_match('a?c', 'abc'))
        self.assertTrue(glob_match('a?c', 'aXc'))
        self.assertFalse(glob_match('a?c', 'ac'))
        self.assertFalse(glob_match('a?c', 'abb'))

    def test_complex(self):
        self.assertTrue(glob_match('a*b*c', 'aXbYc'))
        self.assertTrue(glob_match('a*b*c', 'abc'))
        self.assertFalse(glob_match('a*b*c', 'aXbYd'))
        self.assertTrue(glob_match('a**b', 'ab'))

    def test_empty(self):
        self.assertTrue(glob_match('', ''))
        self.assertFalse(glob_match('', 'a'))
        self.assertFalse(glob_match('a', ''))

if __name__ == '__main__':
    unittest.main()
