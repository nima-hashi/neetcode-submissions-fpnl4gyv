class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        ROWS = len(heights)
        COLS = len(heights[0])

        reachedPacific = set()
        reachedAtlantic = set()

        DIRECTIONS = [(0,1), (1,0), (0,-1), (-1,0)]

        def dfs(r, c, visited):
            visited.add((r, c))

            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc

                if (0 <= nr < ROWS and 0 <= nc < COLS) and (nr, nc) not in visited and heights[nr][nc] >= heights[r][c]:
                    dfs(nr, nc, visited)


        
        for r in range(ROWS):
            dfs(r, 0, reachedPacific)       # Left border
            dfs(r, COLS - 1, reachedAtlantic) # Right border

        for c in range(COLS):
            dfs(0, c, reachedPacific)         # Top border
            dfs(ROWS - 1, c, reachedAtlantic) # Bottom border
        
        result = []

        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in reachedPacific and (r, c) in reachedAtlantic:
                    result.append([r, c])

        return result


                

        

        