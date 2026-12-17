class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n
        self.components = n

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
        
        self.components -= 1
        return True
        

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        graph = UnionFind(n)
        for u, v in edges:
            graph.union(u,v)
            
            #if graph.union(u,v):
            #    n -= 1
        return graph.components
        
        


        # graph = [[] for i in range(n)]
        # for u, v in edges:
        #     graph[u].append(v)
        #     graph[v].append(u)

        # seen = set()
        # res = 0

        # def dfs(i):
        #     # if i not in seen:
        #     #     seen.add(i)
        #     #     for adj in graph[i]:
        #     #         dfs(adj)
        #     seen.add(i)
        #     for adj in graph[i]:
        #         if adj not in seen:
        #             dfs(adj)


            
        
        # for i in range(n):
        #     if i not in seen:
        #         dfs(i)
        #         res += 1
        
        # return res

        