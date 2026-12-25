# Topological Sort

Implement a function `topological_sort` that performs a topological sort of a directed graph.

The graph is represented as a dictionary mapping each node to a list of its outgoing neighbors. An edge `u -> v` means `u` must come before `v` in the result.

Signature:
```python
def topological_sort(graph: Dict[str, List[str]]) -> List[str]:
```

Return a list of all nodes in a topological order. If the graph contains a cycle, raise `ValueError`.

Edge cases to respect:
- Nodes that appear only as dependencies (values) must be included in the result even if they are not keys in the input.
- The graph may contain disconnected components.
- An empty graph returns an empty list.
- Duplicate edges and self-loops should be handled; self-loops are cycles.
