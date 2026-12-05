import unittest
from solution import diff

class TestDiff(unittest.TestCase):

    def test_both_empty(self):
        self.assertEqual(diff([], []), [])

    def test_one_empty(self):
        self.assertEqual(diff([], [1, 2]), [('add', 1), ('add', 2)])
        self.assertEqual(diff([1, 2], []), [('del', 1), ('del', 2)])

    def test_identical_lists(self):
        a = ['a', 'b', 'c']
        self.assertEqual(diff(a, a[:]), [('same', x) for x in a])

    def test_completely_different(self):
        self.assertEqual(
            diff([1, 2, 3], ['x', 'y']),
            [('del', 1), ('del', 2), ('del', 3), ('add', 'x'), ('add', 'y')]
        )

    def test_mixed_changes(self):
        self.assertEqual(
            diff(['a', 'b', 'c', 'd'], ['a', 'x', 'c', 'e']),
            [('same', 'a'), ('del', 'b'), ('add', 'x'), ('same', 'c'), ('del', 'd'), ('add', 'e')]
        )

    def test_duplicates(self):
        self.assertEqual(
            diff([1, 2, 1], [1, 1, 2]),
            [('same', 1), ('del', 2), ('same', 1), ('add', 2)]
        )

if __name__ == '__main__':
    unittest.main()
