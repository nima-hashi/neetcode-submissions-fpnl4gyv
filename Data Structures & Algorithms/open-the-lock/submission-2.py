from collections import deque

class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:

        if "0000" in deadends:
            return -1

        deadends.append("0000")
        seen = set(deadends)
        queue = deque([("0000", 0)])


        def bfs():

            while queue:
                combo, moves = queue.popleft()

                if combo == target:
                    return moves

                for i in range(4):
                    moveUp = combo[:i] + str((int(combo[i]) + 1) % 10) + combo[i+1:]
                    moveDown = combo[:i] + str((int(combo[i]) - 1 + 10) % 10) + combo[i+1:]

                    for move in (moveUp, moveDown):
                        if move not in seen:
                            queue.append((move, moves + 1))
                            seen.add(move)
            
            return - 1
        
        return bfs()






        