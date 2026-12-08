import unittest
from solution import interpolate

class TestTemplateInterpolator(unittest.TestCase):
    def test_basic_interpolation(self):
        self.assertEqual(interpolate("Hello, {name}!", {"name": "Alice"}), "Hello, Alice!")

    def test_missing_key_unchanged(self):
        self.assertEqual(interpolate("Hi {name}, you are {age}", {"name": "Bob"}), "Hi Bob, you are {age}")

    def test_escaped_braces(self):
        self.assertEqual(interpolate("Use {{braces}} and {{name}}", {"name": "x"}), "Use {braces} and {name}")
        self.assertEqual(interpolate("{{}}", {}), "{}")

    def test_repeated_and_non_string_values(self):
        self.assertEqual(interpolate("Values: {a}, {b}, {a}", {"a": 1, "b": "two"}), "Values: 1, two, 1")

    def test_empty_template_and_values(self):
        self.assertEqual(interpolate("", {}), "")
        self.assertEqual(interpolate("No placeholders", {}), "No placeholders")

if __name__ == '__main__':
    unittest.main()
