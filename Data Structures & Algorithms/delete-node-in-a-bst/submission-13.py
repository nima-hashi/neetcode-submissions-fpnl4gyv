# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def successor(self, node, key):

        s = node.right
        while s.left:
            s = s.left
        return s
        

    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:

        if not root:
            return None
        
        if root.val > key:
            root.left = self.deleteNode(root.left, key)
        
        elif root.val < key:
            root.right = self.deleteNode(root.right, key)
        
        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            else:
                s = self.successor(root, key)
                root.val = s.val

                root.right = self.deleteNode(root.right, s.val)

        return root

