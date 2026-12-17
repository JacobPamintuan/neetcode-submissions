class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        visited = set()


        adj = [[] for i in range(n)]

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        def bfs(node):
            q = deque([node])

            while q:
                curr = q.popleft()

                visited.add(curr)
                for nei in adj[curr]:
                    if nei not in visited:
                        visited.add(nei)
                        q.append(nei)



        res = 0
        for node in range(n):
            if node not in visited:
                res += 1
                bfs(node)

        return res