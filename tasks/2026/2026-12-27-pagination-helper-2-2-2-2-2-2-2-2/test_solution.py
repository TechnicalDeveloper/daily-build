import unittest

from solution import Pagination


class PaginationTest(unittest.TestCase):

    def test_paginates_basic_collection(self):
        page = Pagination(list(range(1, 11)), page=2, per_page=3)
        self.assertEqual(page.items, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        self.assertEqual(list(page), [4, 5, 6])
        self.assertEqual(len(page), 3)
        self.assertEqual(page.total, 10)
        self.assertEqual(page.total_pages, 4)
        self.assertTrue(page.has_previous)
        self.assertTrue(page.has_next)

    def test_last_page_can_be_short(self):
        page = Pagination(['a', 'b', 'c', 'd', 'e'], page=2, per_page=3)
        self.assertEqual(list(page), ['d', 'e'])
        self.assertEqual(len(page), 2)
        self.assertEqual(page.total_pages, 2)
        self.assertTrue(page.has_previous)
        self.assertFalse(page.has_next)

    def test_empty_collection_returns_empty_first_page(self):
        page = Pagination([], page=1, per_page=10)
        self.assertEqual(list(page), [])
        self.assertEqual(len(page), 0)
        self.assertEqual(page.total, 0)
        self.assertEqual(page.total_pages, 0)
        self.assertFalse(page.has_previous)
        self.assertFalse(page.has_next)

    def test_empty_collection_rejects_other_pages(self):
        with self.assertRaises(IndexError):
            Pagination([], page=2, per_page=10)

    def test_page_out_of_range_raises(self):
        with self.assertRaises(IndexError):
            Pagination([1, 2, 3], page=2, per_page=3)
        with self.assertRaises(IndexError):
            Pagination([1, 2, 3], page=4, per_page=1)

    def test_invalid_parameters_raise(self):
        with self.assertRaises(ValueError):
            Pagination([1, 2, 3], page=0, per_page=2)
        with self.assertRaises(ValueError):
            Pagination([1, 2, 3], page=1, per_page=0)
        with self.assertRaises(ValueError):
            Pagination([1, 2, 3], page=-1, per_page=-1)

    def test_iterable_input_is_supported(self):
        page = Pagination(iter(range(1, 8)), page=2, per_page=3)
        self.assertEqual(list(page), [4, 5, 6])
        self.assertEqual(page.total, 7)


if __name__ == '__main__':
    unittest.main()
