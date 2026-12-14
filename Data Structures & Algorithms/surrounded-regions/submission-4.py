from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:

        ROWS = len(board)
        COLS = len(board[0])
        DIRECTIONS = [(1,0), (0,1), (-1,0), (0,-1)]
        seen = set()
        
        queue = deque([])

        for r in range(ROWS):
            if board[r][0] == "O":
                queue.append((r, 0))
            if board[r][COLS - 1] == "O":
                queue.append((r, COLS - 1))

        for c in range(COLS):
            if board[0][c] == "O":
                queue.append((0, c))
            if board[ROWS - 1][c] == "O":
                queue.append((ROWS-1, c))
        
        while queue:
            r, c = queue.popleft()
            seen.add((r,c))

            for x, y in DIRECTIONS:
                nr, nc = r+x, c+y
                if (0 <= nr < ROWS) and (0 <= nc < COLS) and board[nr][nc] == "O" and (nr, nc) not in seen:
                    queue.append((nr, nc))

        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O" and (r,c) not in seen:
                    board[r][c] = "X"



        

        