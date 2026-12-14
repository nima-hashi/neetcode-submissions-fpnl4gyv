from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:

        ROWS = len(board)
        COLS = len(board[0])
        DIRECTIONS = [(1,0), (0,1), (-1,0), (0,-1)]
        seen = set()
        
        queue = deque([])

        def bfs():
            for r in range(ROWS):
                for c in range(COLS):
                    if board[r][c] == "O" and (r in (0,ROWS -1) or c in (0, COLS-1)):
                        queue.append((r, c))
            
            while queue:
                r, c = queue.popleft()
                seen.add((r,c))

                for x, y in DIRECTIONS:
                    nr, nc = r+x, c+y
                    if (0 <= nr < ROWS) and (0 <= nc < COLS) and board[nr][nc] == "O" and (nr, nc) not in seen:
                        queue.append((nr, nc))

        bfs()
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O" and (r,c) not in seen:
                    board[r][c] = "X"



        

        