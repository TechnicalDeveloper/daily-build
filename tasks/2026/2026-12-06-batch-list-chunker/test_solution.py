import unittest
from solution import chunk

class TestChunk(unittest.TestCase):
    def test_basic_chunking(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_exact_batches(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_size_larger_than_input(self):
        self.assertEqual(chunk([1, 2], 10), [[1, 2]])

    def test_empty_input(self):
        self.assertEqual(chunk([], 3), [])

    def test_invalid_size_raises(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], 0)
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], -1)

    def test_works_with_any_iterable(self):
        self.assertEqual(chunk(range(5), 3), [[0, 1, 2], [3, 4]])
        self.assertEqual(chunk('abcdef', 4), [['a', 'b', 'c', 'd'], ['e', 'f']])

if __name__ == '__main__':
    unittest.main()
