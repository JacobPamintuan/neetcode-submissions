class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        dirs = [
            (-1,0),
            (0, -1),
            (1, 0),
            (0, 1)
        ]

        def multiBFS(rotting):
            steps = 0
            new_rot = 0

            q = deque()
            q.extend(rotting)

            while q:
                
                found = False

                n = len(q)

                for i in range(n):
                    r, c = q.popleft()

                    for dx, dy in dirs:
                        x = r + dx
                        y = c + dy

                        if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and grid[x][y] == 1:
                            found = True
                            grid[x][y] = 2
                            q.append((x,y))
                            new_rot += 1

                if found:
                    steps += 1

                


            return steps, new_rot

        rot = []

        start_rot = 0
        start_fresh = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    rot.append((i,j))
                    start_rot += 1

                elif grid[i][j] == 1:
                    start_fresh += 1

        steps, new_rot =  multiBFS(rot)

        if new_rot == start_fresh:
            return steps

        return -1

