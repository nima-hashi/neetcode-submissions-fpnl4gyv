class UnionFind:
    def __init__(self):
        self.parent = {}
        self.weight = {}
    
    def add(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.weight[x] = 1.0
    
    def find(self, x):
        if x != self.parent[x]:
            orig_parent = self.parent[x]
            self.parent[x] = self.find(self.parent[x])
            self.weight[x] *= self.weight[orig_parent]
        return self.parent[x]

    def union(self, x, y, value):
        self.add(x)
        self.add(y)

        rootX, rootY = self.find(x), self.find(y)

        if rootX != rootY:
            self.parent[rootX] = rootY
            self.weight[rootX] = value * (self.weight[y]/ self.weight[x])
    
    def get_ratio(self, x, y):
        if x not in self.parent or y not in self.parent or self.find(x) != self.find(y):
            return -1
        return self.weight[x] / self.weight[y]
        

            

        

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:

        uF = UnionFind()

        for (u, v), value in zip(equations, values):
            uF.union(u, v, value)
        
        res = []
        
        for u, v in queries:
            res.append(uF.get_ratio(u, v))
        return res
            





        # bfs

        # graph = {}

        # for i in range(len(equations)):
        #     u = equations[i][0]
        #     v = equations[i][1]

        #     if u not in graph:
        #         graph[u] = []
        #     graph[u].append((v,values[i]))

        #     if v not in graph:
        #         graph[v] = []
        #     graph[v].append((u,(1/values[i])))
        
        # #seen = set()
        # #prod = 1.0

        # def bfs(u, v, prod):
        #     seen = set()
        #     queue = deque([(u, prod)])
        #     if u not in graph or v not in graph:
        #         return -1.0
            
        #     if u == v:
        #         return 1.0

        #     seen.add(u) 
        #     while queue:
        #         for i in range(len(queue)):
        #             start, prod = queue.popleft()
        #             for nei, weight in graph[start]:
        #                 if nei not in seen: # ?
        #                     new_prod = weight * prod
        #                     if nei == v:
        #                         return new_prod
        #                     queue.append((nei, new_prod))
        #                     seen.add(nei) 
        #     return -1.0
            

        

        # res = []
        # for i in range(len(queries)):
        #     u = queries[i][0]
        #     v = queries[i][1]
        #     res.append(bfs(u, v, 1.0))
        # return res

            
        # dfs


        # def dfs(u, v, prod, seen):
        #     if u not in graph or v not in graph:
        #         return -1.0
        #     if u == v:
        #         return prod
        #     seen.add(u)
        #     for nei, weight in graph[u]:
        #         if nei not in seen:
        #             ans = dfs(nei, v, prod * weight, seen)
        #             if ans != -1.0:
        #                 return ans
        #     return -1.0
        
        # res = []

        # for i in range(len(queries)):
        #     u = queries[i][0]
        #     v = queries[i][1]
        #     res.append(dfs(u, v, 1.0, set()))

        # return res

        

        