import unittest
from solution import merge_sorted


class TestMergeSorted(unittest.TestCase):

    def test_both_empty(self):
        self.assertEqual(merge_sorted([], []), [])

    def test_left_empty(self):
        self.assertEqual(merge_sorted([], [1, 2, 3]), [1, 2, 3])

    def test_right_empty(self):
        self.assertEqual(merge_sorted([1, 2, 3], []), [1, 2, 3])

    def test_interleaved_lists(self):
        self.assertEqual(
            merge_sorted([1, 3, 5], [2, 4, 6]),
            [1, 2, 3, 4, 5, 6]
        )

    def test_duplicates_across_lists(self):
        self.assertEqual(
            merge_sorted([1, 2, 2, 3], [2, 2, 4]),
            [1, 2, 2, 2, 2, 3, 4]
        )

    def test_exhaustion_after_consuming_all_of_one_list(self):
        self.assertEqual(
            merge_sorted([1, 10, 20], [2, 3, 4, 5]),
            [1, 2, 3, 4, 5, 10, 20]
        )


if __name__ == "__main__":
    unittest.main()
