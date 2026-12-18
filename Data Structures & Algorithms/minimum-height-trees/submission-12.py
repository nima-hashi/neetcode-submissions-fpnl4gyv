from collections import deque

class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:

        if n == 1:
            return [0]

        # graph = [[] for i in range(n)]
        # indegree = [0] * n 

        # for u, v in edges:
        #     graph[u].append(v)
        #     graph[v].append(u)
        #     indegree[u] += 1
        #     indegree[v] += 1
        
        # queue = deque()
        # for i in range(n):
        #     if indegree[i] == 1:
        #         queue.append(i)
        
        # while n > 2:
        #     qLen = len(queue)
        
        #     for i in range(qLen):
        #         node = queue.popleft()
        #         n -= 1
        #         for nei in graph[node]:
        #             indegree[nei] -= 1
        #             if indegree[nei] == 1:
        #                 queue.append(nei)
        
        # return list(queue)


        graph = [[] for i in range(n)]
        indegree = [0] * n 

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
            indegree[u] += 1
            indegree[v] += 1
        
        queue = deque()
        for i in range(n):
            if indegree[i] == 1:
                queue.append(i)
        
        while queue:
            qLen = len(queue)
            if n <= 2:
                return list(queue)
            for i in range(qLen):
                node = queue.popleft()
                n-=1
                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 1:
                        queue.append(nei)