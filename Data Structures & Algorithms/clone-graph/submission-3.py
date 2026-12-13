"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        oldToNew = {}

        def dfs(node):
            if not node:
                return 
            
            if node in oldToNew:
                return oldToNew[node] 

            oldToNew[node] = Node(node.val)
            
            for neighbour in node.neighbors:
                oldToNew[node].neighbors.append(dfs(neighbour))

            return oldToNew[node]

        
        return dfs(node)
                
        

        
        # res = {}

        # def bfs(node):
        #     if not node:
        #         return 

        #     queue = deque([node])
        #     res[node] = Node(node.val)
        #     while queue:
        #         original = queue.popleft()
                
        #         for child in original.neighbors:
        #             if child not in res:
        #                 queue.append(child)
        #                 res[child] = Node(child.val)

        #             res[original].neighbors.append(res[child])

        
        #     return res[node]
        
        # return bfs(node)

        