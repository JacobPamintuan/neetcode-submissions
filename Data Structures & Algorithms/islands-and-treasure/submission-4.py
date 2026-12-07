class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        INF = 2147483647
        
        dirs = [
            (-1,0),
            (0, -1),
            (1, 0),
            (0, 1)
        ]

        def bfs(treasures):
            q = deque()
            q.extend(treasures)
            level = 0

            while q:
                n = len(q)

                for k in range(len(q)):
                    r, c = q.popleft()

                    for dx, dy in dirs:
                        x = r + dx
                        y = c + dy

                        if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and grid[x][y] == INF:
                            grid[x][y] = level + 1
                            q.append((x,y))

                level += 1

                    
        treasures = []     
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    treasures.append((i, j))

        bfs(treasures)