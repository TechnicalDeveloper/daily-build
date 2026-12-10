import unittest
from solution import format_duration

class TestFormatDuration(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(format_duration(0), "now")

    def test_single_second(self):
        self.assertEqual(format_duration(1), "1 second")

    def test_plural(self):
        self.assertEqual(format_duration(62), "1 minute and 2 seconds")

    def test_all_units(self):
        self.assertEqual(format_duration(3661), "1 hour, 1 minute and 1 second")

    def test_years_days(self):
        self.assertEqual(format_duration(31622400), "1 year and 1 day")

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            format_duration(-1)

if __name__ == "__main__":
    unittest.main()
