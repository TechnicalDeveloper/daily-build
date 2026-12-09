import unittest
from solution import is_type, one_of, optional, list_of, all_of, any_of

class TestValidationCombinators(unittest.TestCase):
    def test_is_type(self):
        v = is_type(int)
        self.assertEqual(v(5), [])
        self.assertEqual(v("a"), ["expected int, got str"])

    def test_one_of(self):
        v = one_of("red", "green", "blue")
        self.assertEqual(v("red"), [])
        self.assertEqual(v("yellow"), ["must be one of ('red', 'green', 'blue')"])

    def test_optional(self):
        v = optional(is_type(int))
        self.assertEqual(v(None), [])
        self.assertEqual(v(5), [])
        self.assertEqual(v("x"), ["expected int, got str"])

    def test_list_of(self):
        v = list_of(is_type(int))
        self.assertEqual(v([1,2,3]), [])
        self.assertEqual(v([1,"a"]), ["item 1: expected int, got str"])
        self.assertEqual(v("not list"), ["expected a list"])

    def test_all_of(self):
        v = all_of(is_type(int), one_of(1,2,3))
        self.assertEqual(v(2), [])
        self.assertEqual(v(5), ["must be one of (1, 2, 3)"])
        self.assertEqual(v("a"), ["expected int, got str", "must be one of (1, 2, 3)"])

    def test_any_of(self):
        v = any_of(is_type(int), one_of("a","b"))
        self.assertEqual(v(5), [])
        self.assertEqual(v("a"), [])
        self.assertEqual(v("c"), ["expected int, got str", "must be one of ('a', 'b')"])

if __name__ == "__main__":
    unittest.main()
