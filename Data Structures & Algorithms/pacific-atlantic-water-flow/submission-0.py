class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        rows, cols = len(heights), len(heights[0])
        
        atlantic = set()
        pacific = set()

        directions = [[0,1],[1,0],[0,-1],[-1,0]]

        def bfs(ocean):
            q = deque(ocean)


            while q:
                n = len(q)
                
                for i in range(n):
                    r, c = q.popleft()

                    for dx, dy in directions:
                        x = r + dx
                        y = c + dy

                        if 0 <= x < rows and 0 <= y < cols and (x,y) not in ocean and heights[x][y] >= heights[r][c]:
                            ocean.add((x,y))
                            q.append((x,y))



    
        for j in range(cols):
            pacific.add((0, j))
            atlantic.add((rows - 1, j))

        for i in range(rows):
            pacific.add((i, 0))
            atlantic.add((i, cols - 1))

        bfs(atlantic)
        bfs(pacific)

        res = [list(x) for x in (atlantic & pacific)]

        return res