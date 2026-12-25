from collections import deque
from typing import Dict, List


def topological_sort(graph: Dict[str, List[str]]) -> List[str]:
    nodes = set(graph.keys())
    for neighbors in graph.values():
        nodes.update(neighbors)

    in_degree = {node: 0 for node in nodes}
    for neighbors in graph.values():
        for neighbor in neighbors:
            in_degree[neighbor] += 1

    queue = deque([node for node in nodes if in_degree[node] == 0])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != len(nodes):
        raise ValueError("Graph contains a cycle")

    return order
