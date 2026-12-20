import unittest
from solution import RollingHash

BASE = 257
MOD = 1_000_000_007

def naive_hashes(text, window_size):
    result = []
    for start in range(len(text) - window_size + 1):
        h = 0
        window = text[start:start + window_size]
        for i, ch in enumerate(window):
            h = (h + ord(ch) * pow(BASE, window_size - 1 - i, MOD)) % MOD
        result.append(h)
    return result

class TestRollingHash(unittest.TestCase):
    def test_initial_hash_matches_naive(self):
        rh = RollingHash('hello', 2)
        self.assertEqual(rh.hash(), naive_hashes('hello', 2)[0])

    def test_sliding_matches_naive(self):
        text = 'abcdefgh'
        window_size = 3
        rh = RollingHash(text, window_size)
        naive = naive_hashes(text, window_size)
        hashes = [rh.hash()]
        while True:
            try:
                hashes.append(rh.next())
            except IndexError:
                break
        self.assertEqual(hashes, naive)

    def test_invalid_window_size_zero(self):
        with self.assertRaises(ValueError):
            RollingHash('abc', 0)

    def test_invalid_window_size_too_large(self):
        with self.assertRaises(ValueError):
            RollingHash('abc', 4)

    def test_next_raises_at_end(self):
        rh = RollingHash('abc', 2)
        rh.next()
        with self.assertRaises(IndexError):
            rh.next()

    def test_repeated_hash_does_not_change(self):
        rh = RollingHash('abcde', 3)
        first = rh.hash()
        self.assertEqual(rh.hash(), first)
        self.assertEqual(rh.hash(), first)

if __name__ == '__main__':
    unittest.main()
