class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        visited = [False] * n


        adj = [[] for i in range(n)]

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        def dfs(node):
            visited[node] = True
            for nei in adj[node]:
                if not visited[nei]:
                    dfs(nei)



        res = 0
        for node in range(n):
            if not visited[node]:
                res += 1
                dfs(node)

        return res