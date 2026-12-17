class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        rootX, rootY = self.find(x), self.find(y)

        if rootX == rootY:
            return False

        if self.rank[rootX] < self.rank[rootY]:
            rootX, rootY = rootY, rootX 
        
        self.parent[rootY] = rootX

        if self.rank[rootX] == self.rank[rootY]:
            self.rank[rootX] += 1

        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        # DSU = UnionFind(len(edges) + 1)
        # res = []
        # for u, v in edges:
        #     if not DSU.union(u, v):
        #         res = [u, v]
        # return res

        graph = [[] for i in range(len(edges) + 1)]

        #seen = set()

        def dfs(n, p, seen):
            if n in seen:
                return True
            seen.add(n)
            for c in graph[n]:
                if c == p:
                    continue
                if dfs(c, n, seen):
                    return True
            return False

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
            seen = set()  # Reset for each cycle check
            if dfs(u, -1, seen):
                return [u, v]
        return []
        





        