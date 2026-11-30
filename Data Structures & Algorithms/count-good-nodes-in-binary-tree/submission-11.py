# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        if not root:
            return 0
        
        queue = deque([(root, float("-inf"))])
        res = 0

        while queue:
            qLen = (len(queue))
            for _ in range(qLen):
                node, curMax = queue.pop()
                if node.val >= curMax:
                    res += 1
                curMax = max(curMax, node.val)
                if node.left:
                    queue.append((node.left, curMax))
                if node.right:
                    queue.append((node.right, curMax))
        return res

        # def dfs(node, curMax):
        #     if not node:
        #         return 0
            
        #     good = 1 if node.val >= curMax else 0
            
        #     curMax = max(curMax, node.val)
        #     left = dfs(node.left, curMax)
        #     right = dfs(node.right, curMax)

        #     return good + left + right
        
        # return dfs(root, float("-inf"))
        