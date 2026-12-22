import unittest
from solution import deep_merge

class TestDeepMerge(unittest.TestCase):
    def test_basic_nested_dicts(self):
        base = {"a": 1, "b": {"x": 1, "y": 2}}
        override = {"b": {"y": 3, "z": 4}, "c": 5}
        result = deep_merge(base, override)
        self.assertEqual(result, {"a": 1, "b": {"x": 1, "y": 3, "z": 4}, "c": 5})

    def test_list_concatenation(self):
        base = {"a": [1, 2]}
        override = {"a": [3, 4]}
        result = deep_merge(base, override)
        self.assertEqual(result, {"a": [1, 2, 3, 4]})

    def test_scalar_override(self):
        base = {"a": 1, "b": {"x": 1}}
        override = {"a": 2, "b": 3}
        result = deep_merge(base, override)
        self.assertEqual(result, {"a": 2, "b": 3})

    def test_non_mutation(self):
        base = {"a": 1, "b": {"x": 1}}
        override = {"b": {"y": 2}}
        deep_merge(base, override)
        self.assertEqual(base, {"a": 1, "b": {"x": 1}})
        self.assertEqual(override, {"b": {"y": 2}})

if __name__ == '__main__':
    unittest.main()
