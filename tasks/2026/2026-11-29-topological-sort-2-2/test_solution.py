import unittest
from solution import topological_sort

class TestTopologicalSort(unittest.TestCase):
    def test_empty_graph(self):
        self.assertEqual(topological_sort([], []), [])

    def test_single_vertex(self):
        self.assertEqual(topological_sort(['a'], []), ['a'])

    def test_linear_dependency(self):
        vertices = ['a', 'b', 'c']
        edges = [('a', 'b'), ('b', 'c')]
        order = topological_sort(vertices, edges)
        self.assertIsNotNone(order)
        self.assertLess(order.index('a'), order.index('b'))
        self.assertLess(order.index('b'), order.index('c'))

    def test_disjoint_components(self):
        vertices = ['a', 'b', 'c', 'd']
        edges = [('a', 'b'), ('c', 'd')]
        order = topological_sort(vertices, edges)
        self.assertIsNotNone(order)
        self.assertLess(order.index('a'), order.index('b'))
        self.assertLess(order.index('c'), order.index('d'))

    def test_cycle_detection(self):
        vertices = ['a', 'b', 'c']
        edges = [('a', 'b'), ('b', 'c'), ('c', 'a')]
        self.assertIsNone(topological_sort(vertices, edges))

    def test_complex_dag(self):
        vertices = [0, 1, 2, 3, 4, 5]
        edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
        order = topological_sort(vertices, edges)
        self.assertIsNotNone(order)
        # Validate the order: for every edge (u,v), u must appear before v
        pos = {v: i for i, v in enumerate(order)}
        for u, v in edges:
            self.assertLess(pos[u], pos[v])

if __name__ == '__main__':
    unittest.main()
