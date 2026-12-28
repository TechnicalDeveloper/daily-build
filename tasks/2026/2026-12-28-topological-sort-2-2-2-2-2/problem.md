# Topological Sort of a DAG

Write a function `topologicalSort(edges: Edge[]): string[]` that takes an array of directed edges, each represented as a tuple `[from, to]` meaning `from` must appear before `to` in the ordering. The function returns an array containing all unique nodes from the edges in a valid topological order. If the graph contains a cycle, throw an `Error`. If there are no edges, return an empty array.

Edge cases:
- Graph with no edges returns `[]`.
- Disconnected components: any valid interleaving that respects each edge is accepted.
- Cyclic graph: must throw an `Error`.

Signature: `export type Edge = [string, string]; export function topologicalSort(edges: Edge[]): string[];`
