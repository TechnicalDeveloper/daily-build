import unittest
from solution import topological_sort

class TestTopologicalSort(unittest.TestCase):
    def test_empty_graph(self):
        self.assertEqual(topological_sort({}), [])

    def test_simple_linear(self):
        graph = {
            'a': ['b'],
            'b': ['c'],
            'c': []
        }
        result = topological_sort(graph)
        self.assertEqual(result, ['a', 'b', 'c'])

    def test_diamond_dependency(self):
        graph = {
            'a': ['b', 'c'],
            'b': ['d'],
            'c': ['d'],
            'd': []
        }
        result = topological_sort(graph)
        self.assertEqual(result, ['a', 'b', 'c', 'd'])

    def test_disconnected_components(self):
        graph = {
            'x': ['y'],
            'y': [],
            'p': ['q'],
            'q': []
        }
        result = topological_sort(graph)
        self.assertEqual(len(result), 4)
        self.assertIn('x', result)
        self.assertIn('y', result)
        self.assertIn('p', result)
        self.assertIn('q', result)
        # Check each edge respects topological order
        self.assertLess(result.index('x'), result.index('y'))
        self.assertLess(result.index('p'), result.index('q'))

    def test_nodes_only_as_successors(self):
        graph = {
            'a': ['b', 'c'],
            'b': [],
            # 'c' not a key but appears as successor
        }
        result = topological_sort(graph)
        self.assertEqual(result, ['a', 'b', 'c'])

    def test_cycle_raises_error(self):
        graph = {
            'a': ['b'],
            'b': ['a']
        }
        with self.assertRaises(ValueError):
            topological_sort(graph)

    def test_multiple_valid_orders(self):
        graph = {
            'a': ['b', 'c'],
            'b': [],
            'c': []
        }
        result = topological_sort(graph)
        self.assertEqual(result, ['a', 'b', 'c'])

if __name__ == '__main__':
    unittest.main()
