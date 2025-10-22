from collections import deque
def bfs_shortest_path(graph, start, end):
    queue = deque([[start]])  
    visited = {start}
    if start == end:
        return [start]
    while queue:
        path = queue.popleft()
        node = path[-1]
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                if neighbor == end:
                    return new_path
                queue.append(new_path)
    return None
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
start_node = 'A'
end_node = 'F'
path = bfs_shortest_path(graph, start_node, end_node)
if path:
    print(f"Shortest path from {start_node} to {end_node}: {' -> '.join(path)}")
else:
    print(f"{start_node} se {end_node} tak koi path nahi hai")