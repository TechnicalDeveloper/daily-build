import unittest
from solution import chunk


class TestChunk(unittest.TestCase):

    def test_chunk_even_list(self):
        self.assertEqual(list(chunk([1, 2, 3, 4], 2)), [[1, 2], [3, 4]])

    def test_chunk_with_last_partial_batch(self):
        self.assertEqual(list(chunk([1, 2, 3, 4, 5], 2)), [[1, 2], [3, 4], [5]])

    def test_empty_iterable(self):
        self.assertEqual(list(chunk([], 3)), [])

    def test_size_larger_than_iterable(self):
        self.assertEqual(list(chunk([1, 2], 10)), [[1, 2]])

    def test_size_one(self):
        self.assertEqual(list(chunk([1, 2, 3], 1)), [[1], [2], [3]])

    def test_size_zero_raises(self):
        with self.assertRaises(ValueError):
            list(chunk([1, 2, 3], 0))

    def test_size_negative_raises(self):
        with self.assertRaises(ValueError):
            list(chunk([1, 2, 3], -1))

    def test_works_with_iterator(self):
        self.assertEqual(list(chunk(iter([10, 20, 30, 40, 50]), 3)), [[10, 20, 30], [40, 50]])


if __name__ == '__main__':
    unittest.main()
