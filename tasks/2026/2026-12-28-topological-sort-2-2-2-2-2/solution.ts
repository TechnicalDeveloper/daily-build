export type Edge = [string, string];

export function topologicalSort(edges: Edge[]): string[] {
    const adj = new Map<string, Set<string>>();
    const indegree = new Map<string, number>();

    // Initialize maps with all nodes from edges
    for (const [from, to] of edges) {
        if (!adj.has(from)) adj.set(from, new Set());
        if (!adj.has(to)) adj.set(to, new Set());
        if (!indegree.has(from)) indegree.set(from, 0);
        if (!indegree.has(to)) indegree.set(to, 0);
    }

    // Build adjacency and indegree
    for (const [from, to] of edges) {
        if (!adj.get(from)!.has(to)) {
            adj.get(from)!.add(to);
            indegree.set(to, (indegree.get(to) || 0) + 1);
        }
    }

    // Kahn's algorithm
    const queue: string[] = [];
    for (const [node, deg] of indegree) {
        if (deg === 0) queue.push(node);
    }

    const order: string[] = [];
    while (queue.length > 0) {
        const node = queue.shift()!;
        order.push(node);
        for (const neighbor of adj.get(node) || []) {
            const newDeg = (indegree.get(neighbor) || 0) - 1;
            indegree.set(neighbor, newDeg);
            if (newDeg === 0) queue.push(neighbor);
        }
    }

    if (order.length !== indegree.size) {
        throw new Error("Graph has a cycle");
    }

    return order;
}
