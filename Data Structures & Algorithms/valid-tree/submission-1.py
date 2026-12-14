class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        # connected, undirected, acyclic graph

        if len(edges) != n-1:
            return False

        adj = [[] for _ in range(n)]

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()

        def dfs(node):
            visited.add(node)
            for nei in adj[node]:
                if nei not in visited:
                    dfs(nei)

        dfs(0)

        return len(visited) == n