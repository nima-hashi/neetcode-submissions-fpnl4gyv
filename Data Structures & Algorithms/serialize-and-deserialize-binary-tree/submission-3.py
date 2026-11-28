# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:

        if not root:
            return "NULL"

        res = []
        queue = deque([root])

        while queue:
            node = queue.popleft()
            if not node:
                res.append("NULL")
            else:
                res.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
        return ",".join(res)

        # s = []

        # def dfs(node):
        #     if not node:
        #         s.append("NULL")
        #         return
            
        #     s.append(str(node.val))
        #     dfs(node.left)
        #     dfs(node.right)
        
        # dfs(root)
        # return ",".join(s)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        # "1,2,#,#,3,4,#,#,5,#,#"

        vals = data.split(",")
        if vals[0] == "NULL":
            return None
        
        root = TreeNode(vals[0])
        queue = deque([root])
        index = 1

        while queue:
            node = queue.popleft()
            if vals[index] != "NULL":
                node.left = TreeNode(vals[index])
                queue.append(node.left)
            index += 1
            if vals[index] != "NULL":
                node.right = TreeNode(vals[index])
                queue.append(node.right)
            index += 1
        return root








        # data = data.split(",")

        # index = 0

        # def dfs():
        #     nonlocal index

        #     if data[index] == "NULL":
        #         index += 1
        #         return None
            
        #     node = TreeNode(int(data[index]))
        #     index += 1
        #     node.left = dfs()
        #     node.right = dfs()
        #     return node
        
        # return dfs()









