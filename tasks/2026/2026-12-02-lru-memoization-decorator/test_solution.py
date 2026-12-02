import unittest
from solution import memoize

class TestMemoize(unittest.TestCase):

    def test_caches_results(self):
        call_count = 0
        @memoize()
        def add(a, b):
            nonlocal call_count
            call_count += 1
            return a + b

        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(call_count, 1)

    def test_lru_eviction(self):
        call_count = 0
        @memoize(maxsize=2)
        def square(n):
            nonlocal call_count
            call_count += 1
            return n * n

        square(1)  # cache (1) -> [1]
        square(2)  # cache (2) -> [1,2]
        square(1)  # 1 recently used -> [2,1]
        square(3)  # evict 2 -> [1,3]

        self.assertEqual(square(2), 4)  # recompute, cache now [3,2]
        self.assertEqual(call_count, 4)  # calls: 1,2,1->hit,3,2->miss (so 4 executions)

    def test_unhashable_args_raise_typeerror(self):
        @memoize()
        def foo(x):
            return x

        with self.assertRaises(TypeError):
            foo([1, 2, 3])

    def test_exception_not_cached(self):
        call_count = 0
        @memoize()
        def risky(x):
            nonlocal call_count
            call_count += 1
            if x == 0:
                raise ValueError("zero")
            return x * 2

        with self.assertRaises(ValueError):
            risky(0)
        with self.assertRaises(ValueError):
            risky(0)
        self.assertEqual(call_count, 2)  # both attempts executed

    def test_maxsize_zero_no_caching(self):
        call_count = 0
        @memoize(maxsize=0)
        def identity(x):
            nonlocal call_count
            call_count += 1
            return x

        self.assertEqual(identity(5), 5)
        self.assertEqual(identity(5), 5)
        self.assertEqual(call_count, 2)  # always recompute

if __name__ == '__main__':
    unittest.main()
