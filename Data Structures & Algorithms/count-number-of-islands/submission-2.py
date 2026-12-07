class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        count = 0
        
        q = deque()

        dirs = [
            (-1,0),
            (0, -1),
            (1, 0),
            (0, 1)
        ]

        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == "0":
                    continue

                q = deque()
                q.append((i,j))
                grid[i][j] = "0"
                count += 1

                while q:
                    n = len(q)


                    for k in range(n):
                        r,c = q.popleft()
                        grid[r][c] = "0"
                        

                        for dx, dy in dirs:
                            x = r + dx
                            y = c + dy

                            if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and grid[x][y] == "1":
                                grid[x][y] = "0"
                                q.append((x,y))

        return count

