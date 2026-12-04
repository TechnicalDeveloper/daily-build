import unittest

from solution import merge_intervals


class MergeIntervalsTest(unittest.TestCase):

    def test_empty_list_returns_empty(self):
        self.assertEqual(merge_intervals([]), [])

    def test_single_interval_is_unchanged(self):
        self.assertEqual(merge_intervals([(3, 7)]), [(3, 7)])

    def test_merges_overlapping_intervals(self):
        self.assertEqual(merge_intervals([(1, 5), (2, 6), (4, 8)]), [(1, 8)])

    def test_merges_adjacent_intervals(self):
        self.assertEqual(merge_intervals([(1, 2), (2, 3)]), [(1, 3)])

    def test_merges_unsorted_and_nested_intervals(self):
        self.assertEqual(merge_intervals([(10, 20), (1, 30), (12, 15)]), [(1, 30)])

    def test_keeps_disjoint_intervals_separate(self):
        self.assertEqual(merge_intervals([(1, 2), (3, 4), (5, 6)]), [(1, 2), (3, 4), (5, 6)])

    def test_merges_chain_with_gap(self):
        self.assertEqual(merge_intervals([(1, 2), (2, 3), (4, 5)]), [(1, 3), (4, 5)])


if __name__ == '__main__':
    unittest.main()
