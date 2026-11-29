from collections import deque, defaultdict

def topological_sort(vertices, edges):
    """
    Perform a topological sort on a directed acyclic graph (DAG).

    Args:
        vertices: list of vertex identifiers (any hashable type).
        edges: list of (u, v) tuples representing a directed edge from u to v.

    Returns:
        List of vertices in topological order, or None if the graph has a cycle.
    """
    # Build adjacency list and in-degree map
    adj = defaultdict(list)
    in_degree = {v: 0 for v in vertices}

    for u, v in edges:
        if u not in in_degree or v not in in_degree:
            raise ValueError("Edge references a vertex not in vertices list.")
        adj[u].append(v)
        in_degree[v] += 1

    # Queue of nodes with in-degree 0
    queue = deque([v for v in vertices if in_degree[v] == 0])
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in adj[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # If we've visited all vertices, it's a DAG
    if len(result) != len(vertices):
        return None
    return result
