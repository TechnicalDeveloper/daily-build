import unittest
from solution import RollingHash

def naive_hash(s):
    h = 0
    for ch in s:
        h = (h * 256 + ord(ch)) % 1_000_000_007
    return h

class TestRollingHash(unittest.TestCase):

    def test_initial_hash_matches_naive(self):
        text = 'hello world'
        rh = RollingHash(text, 5)
        self.assertEqual(rh.hash(), naive_hash(text[:5]))

    def test_slide_matches_naive(self):
        text = 'abcdefgh'
        rh = RollingHash(text, 3)
        for i in range(1, len(text) - 2):
            rh.slide()
            self.assertEqual(rh.hash(), naive_hash(text[i:i+3]))

    def test_slide_raises_at_end(self):
        text = 'abcde'
        rh = RollingHash(text, 4)
        rh.slide()
        with self.assertRaises(IndexError):
            rh.slide()

    def test_invalid_window_size(self):
        with self.assertRaises(ValueError):
            RollingHash('abc', 0)
        with self.assertRaises(ValueError):
            RollingHash('abc', 4)

    def test_window_equals_text_length(self):
        text = 'abcabc'
        rh = RollingHash(text, len(text))
        self.assertEqual(rh.hash(), naive_hash(text))
        with self.assertRaises(IndexError):
            rh.slide()

    def test_single_character_window(self):
        text = 'abc'
        rh = RollingHash(text, 1)
        self.assertEqual(rh.hash(), ord('a'))
        rh.slide()
        self.assertEqual(rh.hash(), ord('b'))
        rh.slide()
        self.assertEqual(rh.hash(), ord('c'))
