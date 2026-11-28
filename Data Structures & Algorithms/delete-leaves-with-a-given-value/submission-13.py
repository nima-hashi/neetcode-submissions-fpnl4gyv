# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:

        #iterative

        if not root:
            return None
        
        stack = [(root, None, False)]

        while stack:
            cur, parent, visited = stack.pop()
            if cur:
                if visited:
                    if not cur.left and not cur.right and cur.val == target:
                        if not parent:
                            return None
                        if parent.left == cur:
                            parent.left = None
                        else:
                            parent.right = None
                else:
                    stack.append((cur, parent, True))
                    if cur.left:
                        stack.append((cur.left, cur, False))
                    if cur.right:
                        stack.append((cur.right, cur, False))
        return root

    






        #dfs

        # if not root:
        #     return None

        # root.left = self.removeLeafNodes(root.left, target)
        # root.right = self.removeLeafNodes(root.right, target)

        # if not root.left and not root.right and root.val == target:
        #     return None
        
        # return root
        