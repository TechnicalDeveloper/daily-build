import unittest
from solution import similarity


class TestBigramJaccardSimilarity(unittest.TestCase):

    def test_identical_strings(self):
        self.assertEqual(similarity("hello", "hello"), 1.0)

    def test_completely_different_strings(self):
        self.assertEqual(similarity("abc", "xyz"), 0.0)

    def test_partial_overlap(self):
        self.assertAlmostEqual(similarity("night", "nacht"), 1 / 7)

    def test_both_empty_strings(self):
        self.assertEqual(similarity("", ""), 1.0)

    def test_one_empty_string(self):
        self.assertEqual(similarity("abc", ""), 0.0)
        self.assertEqual(similarity("", "xyz"), 0.0)

    def test_single_character_strings(self):
        self.assertEqual(similarity("a", "a"), 1.0)
        self.assertEqual(similarity("a", "b"), 0.0)

    def test_shared_bigram(self):
        self.assertAlmostEqual(similarity("ab", "abc"), 0.5)


if __name__ == "__main__":
    unittest.main()
