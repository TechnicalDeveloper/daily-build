import unittest
from solution import topological_sort


class TestTopologicalSort(unittest.TestCase):
    def test_empty_graph(self):
        self.assertEqual(topological_sort({}), [])

    def test_single_node(self):
        self.assertEqual(topological_sort({"a": []}), ["a"])

    def test_linear_graph(self):
        graph = {"a": ["b"], "b": ["c"]}
        self.assertEqual(topological_sort(graph), ["a", "b", "c"])

    def test_disconnected_graph(self):
        graph = {"a": [], "b": [], "c": ["d"]}
        result = topological_sort(graph)
        self.assertEqual(set(result), {"a", "b", "c", "d"})
        self.assertLess(result.index("c"), result.index("d"))

    def test_dependency_only_nodes(self):
        graph = {"a": ["b"], "c": ["b"]}
        result = topological_sort(graph)
        self.assertEqual(set(result), {"a", "b", "c"})
        self.assertLess(result.index("a"), result.index("b"))
        self.assertLess(result.index("c"), result.index("b"))

    def test_cycle_raises(self):
        graph = {"a": ["b"], "b": ["a"]}
        with self.assertRaises(ValueError):
            topological_sort(graph)

    def test_self_loop_raises(self):
        graph = {"a": ["a"]}
        with self.assertRaises(ValueError):
            topological_sort(graph)


if __name__ == "__main__":
    unittest.main()
