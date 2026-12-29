from collections import deque

def topological_sort(graph):
    # Collect all nodes (keys and values)
    nodes = set(graph.keys())
    for successors in graph.values():
        nodes.update(successors)
    
    # Initialize indegree for all nodes
    indegree = {node: 0 for node in nodes}
    for node, successors in graph.items():
        for succ in successors:
            indegree[succ] += 1
    
    # Queue nodes with indegree 0
    queue = deque([node for node in nodes if indegree[node] == 0])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        for succ in graph.get(node, []):
            indegree[succ] -= 1
            if indegree[succ] == 0:
                queue.append(succ)
    
    if len(result) != len(nodes):
        raise ValueError("Graph contains a cycle")
    
    return result
