class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        # connected, undirected, acyclic graph

        if len(edges) != n-1:
            return False

        adj = [[] for _ in range(n)]

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = {0}
        q = deque([0])

        while q:
            node = q.popleft()

            for nei in adj[node]:
                if nei not in visited:

                    visited.add(nei)
                    q.append(nei)


        return len(visited) == n