import unittest
from solution import deep_merge

class TestDeepMerge(unittest.TestCase):
    def test_flat_merge(self):
        base = {'a': 1, 'b': 2}
        override = {'b': 3, 'c': 4}
        result = deep_merge(base, override)
        self.assertEqual(result, {'a': 1, 'b': 3, 'c': 4})

    def test_nested_dict_merge(self):
        base = {'a': {'x': 1, 'y': 2}, 'b': 3}
        override = {'a': {'y': 4, 'z': 5}}
        result = deep_merge(base, override)
        self.assertEqual(result, {'a': {'x': 1, 'y': 4, 'z': 5}, 'b': 3})

    def test_override_non_dict_over_dict(self):
        base = {'a': {'x': 1}}
        override = {'a': 2}
        result = deep_merge(base, override)
        self.assertEqual(result, {'a': 2})

    def test_no_mutation(self):
        base = {'a': {'x': 1}, 'b': 2}
        override = {'a': {'y': 3}, 'c': 4}
        base_copy = dict(base)
        override_copy = dict(override)
        deep_merge(base, override)
        self.assertEqual(base, base_copy)
        self.assertEqual(override, override_copy)

    def test_lists_replaced(self):
        base = {'a': [1, 2]}
        override = {'a': [3]}
        result = deep_merge(base, override)
        self.assertEqual(result, {'a': [3]})

if __name__ == '__main__':
    unittest.main()
