from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])
        DIRECTIONS = [(0,1), (1,0), (0,-1), (-1,0)]
        freshOranges = 0

        queue = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r,c))
                if grid[r][c] == 1:
                    freshOranges += 1

        

        mins = 0
        while queue:
            qLen = len(queue)
            rotted = False
            for i in range(qLen):
                r, c = queue.popleft()

                for dx, dy in DIRECTIONS:
                    nr, nc = r+dx, c+dy
                    if( 0 <= nr < ROWS) and (0 <= nc < COLS) and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        freshOranges -= 1
                        queue.append((nr, nc))
                        rotted = True
            if rotted:
                mins += 1
        
        if freshOranges == 0:
            return mins


        return -1
        