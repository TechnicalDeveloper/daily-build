import unittest
from solution import interpolate

class TestInterpolate(unittest.TestCase):
    def test_basic_substitution(self):
        self.assertEqual(interpolate("Hello, {name}!", {"name": "World"}), "Hello, World!")

    def test_multiple_and_non_string_values(self):
        self.assertEqual(interpolate("{a}-{b}", {"a": 1, "b": 2.5}), "1-2.5")

    def test_escaped_braces(self):
        self.assertEqual(interpolate("{{name}}", {"name": "x"}), "{name}")
        self.assertEqual(interpolate("a {{ b }} c", {}), "a { b } c")

    def test_missing_key_raises(self):
        with self.assertRaises(KeyError):
            interpolate("{missing}", {})

    def test_unmatched_and_empty_braces_remain(self):
        self.assertEqual(interpolate("a {b", {}), "a {b")
        self.assertEqual(interpolate("a } b", {}), "a } b")
        self.assertEqual(interpolate("{}", {"": "x"}), "{}")

if __name__ == "__main__":
    unittest.main()
