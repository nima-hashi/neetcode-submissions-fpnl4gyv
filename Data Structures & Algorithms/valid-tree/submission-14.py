class UnionFind:
    def __init__(self, n):
        self.comps = n
        self.parent = list(range(n))
        self.rank = [1] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX == rootY:
            return False
        
        self.comps -= 1
        if self.rank[rootX] < self.rank[rootY]:
            rootX, rootY = rootY, rootX
        
        self.parent[rootY] = rootX
        
        if self.rank[rootX] == self.rank[rootY]:
            self.rank[rootX] += 1

        return True

    def components(self):
        return self.comps

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) != (n-1):
            return False
        
        root = UnionFind(n)
        for u, v in edges:
            if not root.union(u, v):
                return False
        return root.components() == 1

        






        # if len(edges) > (n - 1):
        #     return False

        # graph = [[] for i in range(n)]
        # for u, v in edges:
        #     graph[u].append(v)
        #     graph[v].append(u)
        
        # seen = set()

        # def dfs(node, parent):
        #     if node in seen:
        #         return False

        #     seen.add(node)
        #     for child in graph[node]:
        #         if child == parent:
        #             continue
        #         if not dfs(child, node):
        #             return False
        #     return True
        
        # return dfs(0, -1) and len(seen) == n

      