class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        ROWS = len(grid)
        COLS = len(grid[0])
        area = 0
        seen = set()
        DIRECTIONS = [(1,0), (0,1), (-1,0), (0,-1)]

        def dfs(r, c):

            if (r, c) in seen:
                return 0
            
            seen.add((r, c))
            area = 1  # Count the current land cell

            for x, y in DIRECTIONS:
                nx, ny = x+r, y+c
                if (0 <= nx < ROWS and 0 <= ny < COLS) and grid[nx][ny] == 1:
                    area += dfs(nx, ny)
                    
            return area
            
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r,c) not in seen:
                    area = max(area, dfs(r, c))
        return area
        