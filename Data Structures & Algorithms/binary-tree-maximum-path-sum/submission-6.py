# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        maxPath = float("-inf")

        def dfs(node):
            nonlocal maxPath

            if not node:
                return 0

            leftMax = max(0, dfs(node.left))
            rightMax = max(0, dfs(node.right))
            maxPath = max(maxPath, node.val + leftMax + rightMax)
            return node.val + max(leftMax, rightMax)

        dfs(root)
        
        return maxPath
            


        