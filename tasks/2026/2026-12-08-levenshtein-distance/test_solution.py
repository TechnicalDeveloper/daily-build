import unittest
from solution import levenshtein_distance

class TestLevenshteinDistance(unittest.TestCase):
    def test_empty_strings(self):
        self.assertEqual(levenshtein_distance('', ''), 0)
        self.assertEqual(levenshtein_distance('', 'abc'), 3)
        self.assertEqual(levenshtein_distance('abc', ''), 3)

    def test_identical_strings(self):
        self.assertEqual(levenshtein_distance('hello', 'hello'), 0)
        self.assertEqual(levenshtein_distance('', ''), 0)

    def test_one_edit(self):
        # substitution
        self.assertEqual(levenshtein_distance('cat', 'cut'), 1)
        # insertion
        self.assertEqual(levenshtein_distance('cat', 'cats'), 1)
        # deletion
        self.assertEqual(levenshtein_distance('cats', 'cat'), 1)

    def test_multiple_edits(self):
        self.assertEqual(levenshtein_distance('kitten', 'sitting'), 3)
        self.assertEqual(levenshtein_distance('flaw', 'lawn'), 2)

    def test_case_sensitive(self):
        self.assertEqual(levenshtein_distance('Hello', 'hello'), 1)
        self.assertEqual(levenshtein_distance('ABC', 'abc'), 3)

if __name__ == '__main__':
    unittest.main()
