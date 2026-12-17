class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        graph = [[] for i in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        seen = set()
        res = 0

        def dfs(i):
            # if i not in seen:
            #     seen.add(i)
            #     for adj in graph[i]:
            #         dfs(adj)
            seen.add(i)
            for adj in graph[i]:
                if adj not in seen:
                    dfs(adj)


            
        
        for i in range(n):
            if i not in seen:
                dfs(i)
                res += 1
        
        return res

        