#program 2-

from collections import deque
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()
    
    if node not in visited:
        print(node, end=" ")  
        visited.add(node)     
        
        for neighbor in graph[node]:
            dfs(graph, neighbor, visited)

print("DFS Traversal:")
dfs(graph, 'A')