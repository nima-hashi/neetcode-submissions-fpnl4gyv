class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:

        graph = {}

        for i in range(len(equations)):
            u = equations[i][0]
            v = equations[i][1]

            if u not in graph:
                graph[u] = []
            graph[u].append((v,values[i]))

            if v not in graph:
                graph[v] = []
            graph[v].append((u,(1/values[i])))
        
        #seen = set()
        #prod = 1.0

        def dfs(u, v, prod, seen):
            if u not in graph or v not in graph:
                return -1.0
            if u == v:
                return prod
            seen.add(u)
            for nei, weight in graph[u]:
                if nei not in seen:
                    ans = dfs(nei, v, prod * weight, seen)
                    if ans != -1.0:
                        return ans
            return -1.0
        
        res = []

        for i in range(len(queries)):
            u = queries[i][0]
            v = queries[i][1]
            res.append(dfs(u, v, 1.0, set()))

        return res

        

        