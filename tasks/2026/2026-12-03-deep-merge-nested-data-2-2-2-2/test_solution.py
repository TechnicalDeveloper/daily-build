# test_deep_merge.py

import unittest
from solution import deep_merge

class DeepMergeTestCase(unittest.TestCase):
    def test_shallow_merge_overrides(self):
        base = {'a': 1, 'b': 2}
        overlay = {'b': 3, 'c': 4}
        expected = {'a': 1, 'b': 3, 'c': 4}
        result = deep_merge(base, overlay)
        self.assertEqual(result, expected)

    def test_nested_dict_recursive_merge(self):
        base = {'config': {'host': 'localhost', 'port': 80}}
        overlay = {'config': {'port': 8080, 'debug': True}}
        expected = {'config': {'host': 'localhost', 'port': 8080, 'debug': True}}
        result = deep_merge(base, overlay)
        self.assertEqual(result, expected)

    def test_non_dict_overrides_nested_dict(self):
        base = {'a': {'x': 1}}
        overlay = {'a': 'not a dict'}
        expected = {'a': 'not a dict'}
        self.assertEqual(deep_merge(base, overlay), expected)

    def test_multiple_overlays_ordering_and_inputs_not_mutated(self):
        base = {'a': {'x': 1, 'y': 2}, 'b': 1}
        overlay1 = {'a': {'y': 3}, 'c': 4}
        overlay2 = {'a': {'z': 5}, 'b': 2}
        expected = {'a': {'x': 1, 'y': 3, 'z': 5}, 'b': 2, 'c': 4}
        result = deep_merge(base, overlay1, overlay2)
        self.assertEqual(result, expected)
        self.assertEqual(base, {'a': {'x': 1, 'y': 2}, 'b': 1})
        self.assertEqual(overlay1, {'a': {'y': 3}, 'c': 4})
        self.assertEqual(overlay2, {'a': {'z': 5}, 'b': 2})

if __name__ == '__main__':
    unittest.main()
