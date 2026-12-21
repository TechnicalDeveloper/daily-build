export function topologicalSort(nodes: string[], edges: [string, string][]): string[] {
  const nodeSet = new Set(nodes);
  if (nodeSet.size !== nodes.length) throw new Error("Duplicate nodes in nodes list");

  const adj = new Map<string, string[]>();
  for (const n of nodes) adj.set(n, []);
  for (const [from, to] of edges) {
    if (!nodeSet.has(from) || !nodeSet.has(to)) throw new Error("Edge references unknown node");
    adj.get(from)!.push(to);
  }

  const visited = new Set<string>();
  const recStack = new Set<string>();
  const result: string[] = [];

  const dfs = (node: string) => {
    if (recStack.has(node)) throw new Error("Cycle detected");
    if (visited.has(node)) return;
    recStack.add(node);
    for (const neighbor of adj.get(node)!) {
      if (recStack.has(neighbor)) throw new Error("Cycle detected");
      if (!visited.has(neighbor)) dfs(neighbor);
    }
    recStack.delete(node);
    visited.add(node);
    result.push(node);
  };

  for (const n of nodes) dfs(n);
  return result.reverse();
}
