# Topological Sort

Implement a function `topologicalSort(nodes: string[], edges: [string, string][])` that returns a topological ordering of the given directed graph. The nodes are unique strings, and each edge is a pair `[from, to]` indicating a directed edge from `from` to `to`. The returned array should contain all nodes in an order such that for every edge `[from, to]`, `from` appears before `to`. If the graph contains a cycle (including a self-loop), throw an `Error`. If an edge references a node not present in `nodes`, throw an `Error`.

Edge cases:
- Empty graph: return `[]`.
- Multiple disconnected components: all nodes should appear.
- Self-loop or cycle: throw.
