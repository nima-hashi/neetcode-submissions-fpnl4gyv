from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])
        seen = set()
        DIRECTIONS = [(0,1), (1,0), (0,-1), (-1,0)]

        queue = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r,c))
                    seen.add((r,c))

        mins = 0
        while queue:
            qLen = len(queue)
            rotted = False
            for i in range(qLen):
                r, c = queue.popleft()

                #seen.add((r,c))
                for dx, dy in DIRECTIONS:
                    nr, nc = r+dx, c+dy
                    if( 0 <= nr < ROWS) and (0 <= nc < COLS) and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        queue.append((nr, nc))
                        rotted = True
            if rotted:
                mins += 1
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1


        return mins
        