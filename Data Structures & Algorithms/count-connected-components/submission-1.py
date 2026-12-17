class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        visited = [False] * n


        adj = [[] for i in range(n)]

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        def bfs(node):
            q = deque([node])

            while q:
                curr = q.popleft()

                visited[node] = True
                for nei in adj[curr]:
                    if not visited[nei]:
                        visited[nei] = True
                        q.append(nei)



        res = 0
        for node in range(n):
            if not visited[node]:
                res += 1
                bfs(node)

        return res