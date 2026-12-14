import unittest
from solution import RollingHash

class TestRollingHash(unittest.TestCase):

    def test_initial_hash_matches_direct(self):
        text = "hello world"
        window = 5
        rh = RollingHash(text, window)
        expected = rh.hash_at(0)
        self.assertEqual(rh.get_current_hash(), expected)

    def test_rolling_matches_direct(self):
        text = "abcdefghij"
        window = 4
        rh = RollingHash(text, window)
        # Check all windows by sliding
        for i in range(len(text) - window + 1):
            expected = rh.hash_at(i)
            self.assertEqual(rh.get_current_hash(), expected)
            if i < len(text) - window:
                rh.slide()

    def test_slide_raises_at_end(self):
        text = "abcde"
        window = 3
        rh = RollingHash(text, window)
        rh.slide()  # now at start 1
        rh.slide()  # now at start 2 (last possible)
        with self.assertRaises(IndexError):
            rh.slide()

    def test_custom_base_mod(self):
        text = "abc"
        window = 2
        base = 4
        mod = 7
        rh = RollingHash(text, window, base, mod)
        # expected hash for "ab": (ord('a')*4 + ord('b')) % 7 = (97*4 + 98) % 7 = (388+98=486) % 7 = 3
        self.assertEqual(rh.get_current_hash(), 486 % 7)
        # slide to "bc": ( (3 - ord('a')*4^1) *4 + ord('c') ) % 7
        # ord('a')*4=388, 3-388=-385, -385 %7= ? ( -385 + 7*55 = -385+385=0), so 0*4+99=99%7=1
        self.assertEqual(rh.slide(), 99 % 7)

    def test_window_too_large_raises(self):
        with self.assertRaises(ValueError):
            RollingHash("abc", 4)

    def test_empty_window(self):
        rh = RollingHash("abc", 0)
        self.assertEqual(rh.get_current_hash(), 0)
        with self.assertRaises(IndexError):
            rh.slide()

if __name__ == '__main__':
    unittest.main()
