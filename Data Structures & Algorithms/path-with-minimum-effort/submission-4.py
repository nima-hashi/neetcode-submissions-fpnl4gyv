import heapq
class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:

        DIRECTIONS = [(1,0), (0,1), (-1,0), (0,-1)]
        ROWS, COLS = len(heights), len(heights[0])

        heap = [[0, 0, 0]]
        visited = set()

        while heap:
            diff, r, c = heapq.heappop(heap)

            if (r,c) in visited:
                continue
            visited.add((r,c))

            if (r, c) == (ROWS-1, COLS-1):
                return diff
            
            for dr, dc in DIRECTIONS:
                nr, nc = r+dr, c+dc

                if (0 <= nr < ROWS) and (0 <= nc < COLS):
                    newDiff = max(diff, abs(heights[r][c] - heights[nr][nc]))
                    if (nr, nc) not in visited:
                        heapq.heappush(heap, [newDiff, nr, nc])

            




        