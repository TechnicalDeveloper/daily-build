# Topological Sort

Implement a function `topological_sort(graph)` that performs a topological sort on a directed acyclic graph (DAG). The graph is represented as a dictionary where each key is a node and its value is a list of nodes that have a directed edge *from* the key node *to* those nodes (i.e., the key must appear before its successors in the output). The function returns a list of all nodes in a valid topological order. If the graph contains a cycle, raise a `ValueError`. If the graph is empty, return an empty list.

Signature: `def topological_sort(graph: dict) -> list`

Edge cases to respect:
- Nodes that appear only as successors (not as keys) must be included in the output.
- The graph may contain multiple disconnected components.
- The input graph may be empty.
- If a cycle exists, raise `ValueError`.
