import unittest
from solution import deep_merge

class TestDeepMerge(unittest.TestCase):
    def test_merge_nested_dicts(self):
        base = {'a': 1, 'b': {'x': 1, 'y': 2}}
        override = {'b': {'y': 3, 'z': 4}}
        expected = {'a': 1, 'b': {'x': 1, 'y': 3, 'z': 4}}
        self.assertEqual(deep_merge(base, override), expected)

    def test_override_scalar(self):
        base = {'a': 1, 'b': 2}
        override = {'a': 10}
        self.assertEqual(deep_merge(base, override), {'a': 10, 'b': 2})

    def test_override_dict_when_base_not_dict(self):
        base = {'a': 1}
        override = {'a': {'x': 1}}
        self.assertEqual(deep_merge(base, override), {'a': {'x': 1}})

    def test_merge_with_empty_dict(self):
        base = {'a': {'b': 1}}
        override = {'a': {}}
        self.assertEqual(deep_merge(base, override), {'a': {'b': 1}})

    def test_non_dict_override_dict(self):
        base = {'a': {'x': 1}}
        override = {'a': 5}
        self.assertEqual(deep_merge(base, override), {'a': 5})

    def test_original_unchanged(self):
        base = {'a': {'b': 1}}
        override = {'a': {'c': 2}}
        deep_merge(base, override)
        self.assertEqual(base, {'a': {'b': 1}})
        self.assertEqual(override, {'a': {'c': 2}})

if __name__ == '__main__':
    unittest.main()
