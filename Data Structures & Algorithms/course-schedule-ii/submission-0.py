class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        # [a, b]
        # b -> a

        inDegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            inDegree[a] += 1
            adj[b].append(a)

        q = deque()

        for i in range(numCourses):
            if inDegree[i] == 0:
                q.append(i)

        res = []
        while q:
            course = q.popleft()
            res.append(course)

            for node in adj[course]:
                inDegree[node] -= 1
                if inDegree[node] == 0:
                    q.append(node)

        if len(res) == numCourses:
            return res

        return []
