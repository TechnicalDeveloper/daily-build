import unittest
from solution import multi_sort

class TestMultiSort(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(multi_sort([], [lambda x: x]), [])

    def test_single_item(self):
        data = [{'name': 'Alice', 'age': 30}]
        result = multi_sort(data, [lambda d: d['age']])
        self.assertEqual(result, data)

    def test_multiple_keys_ordering(self):
        data = [
            {'name': 'Bob', 'age': 20},
            {'name': 'Alice', 'age': 30},
            {'name': 'Carol', 'age': 20},
        ]
        keys = [lambda d: d['age'], lambda d: d['name']]
        result = multi_sort(data, keys)
        expected = [
            {'name': 'Bob', 'age': 20},
            {'name': 'Carol', 'age': 20},
            {'name': 'Alice', 'age': 30},
        ]
        self.assertEqual(result, expected)

    def test_stability_on_ties(self):
        data = [('A', 1), ('B', 1), ('C', 2)]
        result = multi_sort(data, [lambda t: t[1]])
        self.assertEqual(result, [('A', 1), ('B', 1), ('C', 2)])

    def test_stability_multiple_keys_tie(self):
        data = [('a', 1, 5), ('b', 1, 5)]
        result = multi_sort(data, [lambda t: t[1], lambda t: t[2]])
        self.assertEqual(result, [('a', 1, 5), ('b', 1, 5)])

    def test_no_keys_returns_copy(self):
        data = [3, 1, 2]
        result = multi_sort(data, [])
        self.assertEqual(result, data)
        self.assertIsNot(result, data)

    def test_string_keys(self):
        data = ['banana', 'apple', 'cherry']
        result = multi_sort(data, [lambda s: s[0]])
        self.assertEqual(result, ['apple', 'banana', 'cherry'])

if __name__ == '__main__':
    unittest.main()
