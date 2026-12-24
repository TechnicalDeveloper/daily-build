import unittest
from solution import deep_merge

class TestDeepMerge(unittest.TestCase):

    def test_basic_override(self):
        base = {'a': 1, 'b': 2}
        override = {'b': 3, 'c': 4}
        result = deep_merge(base, override)
        self.assertEqual(result, {'a': 1, 'b': 3, 'c': 4})

    def test_nested_dict(self):
        base = {'a': {'x': 1, 'y': 2}}
        override = {'a': {'y': 3, 'z': 4}}
        result = deep_merge(base, override)
        self.assertEqual(result, {'a': {'x': 1, 'y': 3, 'z': 4}})

    def test_list_concatenation(self):
        base = {'a': [1, 2]}
        override = {'a': [3, 4]}
        result = deep_merge(base, override)
        self.assertEqual(result, {'a': [1, 2, 3, 4]})

    def test_scalar_overrides_dict(self):
        base = {'a': {'x': 1}}
        override = {'a': 5}
        result = deep_merge(base, override)
        self.assertEqual(result, {'a': 5})

    def test_mixed_types(self):
        base = {'a': 1, 'b': [1], 'c': {'d': 2}}
        override = {'a': [2], 'b': {'e': 3}, 'c': {'f': 4}}
        result = deep_merge(base, override)
        self.assertEqual(result, {'a': [2], 'b': {'e': 3}, 'c': {'d': 2, 'f': 4}})

if __name__ == '__main__':
    unittest.main()
