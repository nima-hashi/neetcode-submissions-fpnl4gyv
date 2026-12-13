from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        ROWS = len(grid)
        COLS = len(grid[0])
        queue = deque()
        DIRECTIONS = [(0,1), (1,0), (0,-1), (-1,0)]
        

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append((r,c))
        
        while queue:
            r, c = queue.popleft()
            for dx, dy in DIRECTIONS:
                nr, nc = r + dx, c + dy
                if (0 <= nr < ROWS) and (0 <= nc < COLS) and grid[nr][nc] == 2**31 - 1:
                    grid[nr][nc] = grid[r][c] + 1
                    queue.append((nr,nc))
        