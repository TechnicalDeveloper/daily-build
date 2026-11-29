import unittest
from solution import memoize

class TestMemoize(unittest.TestCase):
    def test_basic_caching(self):
        calls = 0
        @memoize(maxsize=128)
        def add(a, b):
            nonlocal calls
            calls += 1
            return a + b
        self.assertEqual(add(1, 2), 3)
        self.assertEqual(add(1, 2), 3)
        self.assertEqual(calls, 1)
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(calls, 2)

    def test_lru_eviction(self):
        calls = 0
        @memoize(maxsize=2)
        def multiply(a, b):
            nonlocal calls
            calls += 1
            return a * b
        multiply(2, 3)
        multiply(3, 4)
        multiply(2, 3)  # hit
        multiply(4, 5)  # evicts (3,4)
        multiply(3, 4)  # miss again
        self.assertEqual(calls, 4)

    def test_keyword_arguments(self):
        calls = 0
        @memoize(maxsize=128)
        def power(base, exp):
            nonlocal calls
            calls += 1
            return base ** exp
        power(base=2, exp=3)
        power(base=2, exp=3)
        self.assertEqual(calls, 1)
        power(2, exp=3)  # different key because positional+keyword
        self.assertEqual(calls, 2)

    def test_unhashable_arguments(self):
        @memoize(maxsize=128)
        def sums(lst):
            return sum(lst)
        with self.assertRaises(TypeError):
            sums([1, 2, 3])

    def test_cache_clear(self):
        calls = 0
        @memoize(maxsize=128)
        def add(a, b):
            nonlocal calls
            calls += 1
            return a + b
        add(1, 2)
        add(1, 2)
        self.assertEqual(calls, 1)
        add.cache_clear()
        add(1, 2)
        self.assertEqual(calls, 2)

    def test_maxsize_zero(self):
        calls = 0
        @memoize(maxsize=0)
        def add(a, b):
            nonlocal calls
            calls += 1
            return a + b
        add(1, 2)
        add(1, 2)
        self.assertEqual(calls, 2)  # no caching

if __name__ == '__main__':
    unittest.main()
