import unittest
from solution import RollingHash

class TestRollingHash(unittest.TestCase):
    def setUp(self):
        self.base = 256
        self.mod = 10**9+7
        self.rh = RollingHash(self.base, self.mod)

    def test_empty_window_hash(self):
        self.assertEqual(self.rh.hash(), 0)

    def test_single_char(self):
        self.rh.load("a")
        self.assertEqual(self.rh.hash(), ord('a') % self.mod)

    def test_append_and_direct_hash(self):
        s = "hello"
        self.rh.load(s)
        expected = 0
        for ch in s:
            expected = (expected * self.base + ord(ch)) % self.mod
        self.assertEqual(self.rh.hash(), expected)

    def test_rolling_sliding(self):
        s = "abcdef"
        k = 3
        self.rh.load(s[:k])
        # compare with direct hash of "abc"
        expected = 0
        for ch in s[:k]:
            expected = (expected * self.base + ord(ch)) % self.mod
        self.assertEqual(self.rh.hash(), expected)
        # slide one char
        self.rh.skip(s[0])
        self.rh.append(s[k])
        expected = 0
        for ch in s[1:k+1]:
            expected = (expected * self.base + ord(ch)) % self.mod
        self.assertEqual(self.rh.hash(), expected)

    def test_large_string_modulo(self):
        s = "x" * 1000
        self.rh.load(s)
        expected = 0
        for ch in s:
            expected = (expected * self.base + ord(ch)) % self.mod
        self.assertEqual(self.rh.hash(), expected)

    def test_skip_empty_raises(self):
        with self.assertRaises(ValueError):
            self.rh.skip('a')

if __name__ == '__main__':
    unittest.main()
