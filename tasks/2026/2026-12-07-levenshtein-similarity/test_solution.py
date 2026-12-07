import unittest
from solution import levenshtein_similarity


class TestLevenshteinSimilarity(unittest.TestCase):

    def test_identical_strings(self):
        self.assertEqual(levenshtein_similarity('hello', 'hello'), 1.0)

    def test_empty_strings(self):
        self.assertEqual(levenshtein_similarity('', ''), 1.0)
        self.assertEqual(levenshtein_similarity('', 'abc'), 0.0)
        self.assertEqual(levenshtein_similarity('abc', ''), 0.0)

    def test_known_edit_distance(self):
        self.assertAlmostEqual(levenshtein_similarity('kitten', 'sitting'), 1.0 - 3 / 7)

    def test_transposition_is_two_edits(self):
        self.assertAlmostEqual(levenshtein_similarity('ab', 'ba'), 0.0)

    def test_case_sensitive(self):
        self.assertAlmostEqual(levenshtein_similarity('Hello', 'hello'), 1.0 - 1 / 5)


if __name__ == '__main__':
    unittest.main()
