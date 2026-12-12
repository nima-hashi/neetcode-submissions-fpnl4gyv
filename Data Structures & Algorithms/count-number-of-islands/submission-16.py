from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        ROWS = len(grid)
        COLS = len(grid[0])
        seen = set()
        res = 0
        DIRECTIONS = [(0,1), (1,0), (0,-1), (-1,0)]

        # def dfs(r, c):

        #     if (r,c) in seen:
        #         return

        #     seen.add((r,c))
        #     for x, y in DIRECTIONS:
        #         nx, ny = x+r, y+c

        #         if (0 <= nx < ROWS and 0 <= ny < COLS) and grid[nx][ny] == "1":
        #             dfs(nx, ny)

        def bfs(r, c):
            
            seen.add((r,c))
            queue = deque([(r,c)])
            while queue:
                row, col = queue.popleft()
                for x, y in DIRECTIONS:
                    nx, ny = row+x, col+y
                    if (0 <= nx < ROWS and 0 <= ny < COLS) and grid[nx][ny] == "1" and (nx, ny) not in seen:
                        queue.append((nx, ny))
                        seen.add((nx, ny))

        
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in seen and grid[r][c] == "1":
                    res += 1
                    bfs(r,c)
        return res
        