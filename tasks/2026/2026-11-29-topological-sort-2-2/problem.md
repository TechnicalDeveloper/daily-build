# Topological Sort of a DAG

Build a function that performs a topological sort on a directed acyclic graph (DAG). The graph is represented by a list of vertices and a list of directed edges, where each edge is a tuple `(u, v)` meaning vertex `u` must appear before vertex `v` in the ordering.

**Signature**

```python
def topological_sort(vertices: list, edges: list[tuple]) -> list | None:
```

Return a list of all vertices in a valid topological order. If the graph contains a cycle, return `None`.

**Edge cases to respect**
- Empty graph (`vertices` and `edges` both empty) returns an empty list `[]`.
- Graph with no edges but multiple vertices returns vertices in any order (each vertex appears exactly once).
- Graph with a cycle returns `None`.
- The input may include vertices with no incident edges (they must appear in the output).
