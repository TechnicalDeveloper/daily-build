import unittest
from solution import paginate

class TestPaginationHelper(unittest.TestCase):

    def test_normal_pagination(self):
        items = list(range(1, 11))  # 1..10
        result = paginate(items, page=2, per_page=3)
        self.assertEqual(result["items"], [4, 5, 6])
        self.assertEqual(result["total_items"], 10)
        self.assertEqual(result["total_pages"], 4)
        self.assertEqual(result["page"], 2)
        self.assertTrue(result["has_prev"])
        self.assertTrue(result["has_next"])

    def test_empty_list(self):
        result = paginate([], page=1, per_page=5)
        self.assertEqual(result["items"], [])
        self.assertEqual(result["total_items"], 0)
        self.assertEqual(result["total_pages"], 0)
        self.assertFalse(result["has_prev"])
        self.assertFalse(result["has_next"])

    def test_page_out_of_range(self):
        items = [1, 2, 3, 4, 5]
        result = paginate(items, page=10, per_page=2)
        self.assertEqual(result["items"], [])
        self.assertEqual(result["total_pages"], 3)
        self.assertEqual(result["page"], 10)
        self.assertFalse(result["has_next"])
        self.assertTrue(result["has_prev"])

    def test_invalid_per_page(self):
        with self.assertRaises(ValueError):
            paginate([1, 2, 3], per_page=0)
        with self.assertRaises(ValueError):
            paginate([1, 2, 3], per_page=-5)

    def test_page_less_than_one(self):
        items = [1, 2, 3]
        result = paginate(items, page=0, per_page=2)
        self.assertEqual(result["page"], 1)
        self.assertEqual(result["items"], [1, 2])
        self.assertFalse(result["has_prev"])

if __name__ == '__main__':
    unittest.main()
