import unittest
from solution import memoize

class TestMemoize(unittest.TestCase):

    def test_basic_caching(self):
        call_count = 0

        @memoize
        def add(a, b):
            nonlocal call_count
            call_count += 1
            return a + b

        self.assertEqual(add(1, 2), 3)
        self.assertEqual(add(1, 2), 3)
        self.assertEqual(call_count, 1)

    def test_different_args(self):
        call_count = 0

        @memoize
        def mul(a, b):
            nonlocal call_count
            call_count += 1
            return a * b

        self.assertEqual(mul(2, 3), 6)
        self.assertEqual(mul(3, 2), 6)
        self.assertEqual(call_count, 2)

    def test_keyword_args_order(self):
        call_count = 0

        @memoize
        def power(base, exp):
            nonlocal call_count
            call_count += 1
            return base ** exp

        self.assertEqual(power(2, exp=3), 8)
        self.assertEqual(power(exp=3, base=2), 8)
        self.assertEqual(call_count, 1)

    def test_unhashable_argument(self):
        @memoize
        def foo(x):
            return x

        with self.assertRaises(TypeError):
            foo([1, 2, 3])

    def test_cache_attribute(self):
        @memoize
        def square(x):
            return x * x

        square(5)
        square(5)
        square(6)
        self.assertIsInstance(square.cache, dict)
        self.assertEqual(len(square.cache), 2)

if __name__ == '__main__':
    unittest.main()
