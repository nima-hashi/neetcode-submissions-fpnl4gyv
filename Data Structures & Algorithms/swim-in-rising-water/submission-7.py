import heapq

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:

        ROWS = len(grid)
        COLS = len(grid[0])
        DIRECTIONS = [(0,1), (1,0), (0,-1), (-1,0)]
        seen = set()

        def dijkstra(x, y):
            heap = [(grid[x][y], x, y)] # node, xcord, ycord
            effort = {(x, y): grid[x][y]} # (xcord, ycord) : effor

            while heap:
                curEffort, curX, curY = heapq.heappop(heap)

                if (curX, curY) == (ROWS-1, COLS-1):
                    return curEffort

                if curEffort > effort[(curX, curY)]:
                    continue
                
                for dx, dy in DIRECTIONS:
                    nx, ny = curX + dx, curY + dy
                    if 0 <= nx < ROWS and 0 <= ny < COLS:
                        new_effort = max(curEffort, grid[nx][ny])
                        if (nx, ny) not in effort or new_effort < effort[(nx,ny)]:
                            effort[(nx,ny)] = new_effort
                            heapq.heappush(heap, (new_effort, nx, ny))
            #return effort
        
        return dijkstra(0,0)
    
        
        