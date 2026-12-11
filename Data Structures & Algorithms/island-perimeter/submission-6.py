from collections import deque
class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:

        ROWS = len(grid)
        COLS = len(grid[0]) 
        visited = set() 
        directions = [(0,1), (1,0), (0,-1), (-1,0)]

        p = 0

        def bfs(r, c):
            nonlocal p

            queue = deque([(r,c)])
            visited.add((r,c))

            while queue:
                x, y = queue.popleft()
                for dx, dy in directions:
                    nr, nc = x + dx, y + dy
                    if not ((0 <= nr < ROWS) and (0 <= nc < COLS)):
                        p += 1
                        continue
                    if grid[nr][nc] == 0:
                        p += 1
                    elif (nr, nc) not in visited:
                        visited.add((nr, nc))
                        queue.append((nr, nc))
                    
            if (r, c) in visited:
                return 
            visited.add((r,c))
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r, c) not in visited:
                    bfs(r, c)
        return p


        # DFS
        # ROWS = len(grid)
        # COLS = len(grid[0]) 
        # visited = set() 
        # p = 0

        # def dfs(r, c):
        #     nonlocal p

        #     visited.add((r, c))

        #     directions = [(0,1), (1,0), (0,-1), (-1,0)]

        #     for x, y in directions:
        #         nr, nc = r + x, c + y
        #         # Out of bounds = perimeter
        #         if not ((0 <= nr < ROWS) and (0 <= nc < COLS)):
        #             p += 1
        #             continue
        #         # Water = perimeter
        #         if grid[nr][nc] == 0:
        #             p += 1
        #         # Unvisited land = explore
        #         elif (nr, nc) not in visited:
        #             dfs(nr, nc)
           


        # for r in range(ROWS):
        #     for c in range(COLS):
        #         if grid[r][c] == 1 and (r, c) not in visited:
        #             dfs(r, c)  

        # return p   