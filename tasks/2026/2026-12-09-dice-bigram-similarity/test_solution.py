import unittest

from solution import similarity


class TestSimilarity(unittest.TestCase):
    def test_identical_strings(self):
        self.assertEqual(similarity('hello', 'hello'), 1.0)

    def test_no_shared_bigrams(self):
        self.assertEqual(similarity('abc', 'xyz'), 0.0)

    def test_empty_and_short_strings(self):
        self.assertEqual(similarity('', ''), 1.0)
        self.assertEqual(similarity('', 'abc'), 0.0)
        self.assertEqual(similarity('a', 'a'), 1.0)
        self.assertEqual(similarity('a', 'b'), 0.0)

    def test_known_dice_coefficient(self):
        self.assertAlmostEqual(similarity('night', 'nacht'), 0.25)

    def test_repeated_bigrams_count_once(self):
        self.assertEqual(similarity('aaa', 'aa'), 1.0)
        self.assertEqual(similarity('aaaa', 'aaa'), 1.0)

    def test_case_sensitive(self):
        self.assertEqual(similarity('ABC', 'abc'), 0.0)


if __name__ == '__main__':
    unittest.main()
