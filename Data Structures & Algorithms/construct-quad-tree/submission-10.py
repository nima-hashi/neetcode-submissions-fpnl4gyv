"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        leafs = {0: Node(0, True), 1:Node(1, True)}

        def dfs(n, r, c):
            
            if n == 1:
                return leafs[grid[r][c]]
            

            n = n // 2
            topLeft = dfs(n, r, c)
            topRight = dfs(n, r, c + n)
            bottomLeft = dfs(n, r + n, c)
            bottomRight = dfs(n, r + n, c + n)

            if topLeft.isLeaf and topRight.isLeaf and bottomLeft.isLeaf and bottomRight.isLeaf and (topLeft.val == topRight.val == bottomLeft.val == bottomRight.val):
                return topLeft
            
            node = Node(False, False, topLeft, topRight, bottomLeft, bottomRight)

            return node
        
        return dfs(len(grid), 0, 0)









        # def dfs(n, r, c):
        #     allSame = True
        #     for i in range(n):
        #         for j in range(n):
        #             if grid[r][c] != grid[r + i][c + j]:
        #                 allSame = False
        #                 break
            
        #     if allSame:
        #         return Node(grid[r][c], True)
            
        #     n = n // 2
        #     topLeft = dfs(n, r, c)
        #     topRight = dfs(n, r, c + n)
        #     bottomLeft = dfs(n, r + n, c)
        #     bottomRight = dfs(n, r + n, c + n)

        #     node = Node(grid[i][j], False,  
        #     topLeft, topRight, bottomLeft, bottomRight)

        #     return node
        

        # return dfs(len(grid), 0, 0)
