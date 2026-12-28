import unittest
from solution import success, failure, all_of, any_of, optional, map, bind, is_type, min_length

class TestValidationCombinators(unittest.TestCase):
    def test_all_of_short_circuits(self):
        v = all_of(is_type(str), min_length(2))
        value, errors = v(5)
        self.assertIsNone(value)
        self.assertEqual(len(errors), 1)
        self.assertIn("expected", errors[0])

    def test_all_of_passes_value_through(self):
        v = all_of(is_type(str), min_length(3))
        value, errors = v("hello")
        self.assertEqual(value, "hello")
        self.assertEqual(errors, [])

    def test_any_of_returns_first_success(self):
        v = any_of(min_length(5), is_type(int))
        value, errors = v(123)
        self.assertEqual(value, 123)
        self.assertEqual(errors, [])

    def test_any_of_collects_errors_when_all_fail(self):
        v = any_of(min_length(5), is_type(int))
        value, errors = v("abc")
        self.assertIsNone(value)
        self.assertEqual(len(errors), 2)

    def test_optional_none(self):
        v = optional(is_type(int))
        value, errors = v(None)
        self.assertIsNone(value)
        self.assertEqual(errors, [])

    def test_optional_runs_inner_validator(self):
        v = optional(is_type(int))
        value, errors = v("not int")
        self.assertIsNone(value)
        self.assertEqual(len(errors), 1)

    def test_map_transforms_value(self):
        v = map(is_type(int), str)
        value, errors = v(42)
        self.assertEqual(value, "42")
        self.assertEqual(errors, [])

    def test_bind_chains_validators(self):
        v = bind(is_type(str), lambda s: min_length(3))
        value, errors = v("hello")
        self.assertEqual(value, "hello")
        self.assertEqual(errors, [])

if __name__ == '__main__':
    unittest.main()
