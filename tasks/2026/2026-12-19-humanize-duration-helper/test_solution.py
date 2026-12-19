import unittest
from solution import humanize_seconds

class TestHumanizeSeconds(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(humanize_seconds(0), "0 seconds")

    def test_single_second(self):
        self.assertEqual(humanize_seconds(1), "1 second")

    def test_single_minute(self):
        self.assertEqual(humanize_seconds(60), "1 minute")

    def test_multiple_units(self):
        self.assertEqual(humanize_seconds(90061), "1 day, 1 hour, 1 minute, 1 second")

    def test_plural_and_combination(self):
        self.assertEqual(humanize_seconds(3661), "1 hour, 1 minute, 1 second")
        self.assertEqual(humanize_seconds(7200), "2 hours")

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            humanize_seconds(-1)

if __name__ == '__main__':
    unittest.main()
