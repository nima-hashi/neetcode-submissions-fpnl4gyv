from collections import deque 

class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:

        # Floyd Warshall Algorithm .. DP

        adj = [[False] * numCourses for i in range(numCourses)]

        for c, p in prerequisites:
            adj[c][p] = True
        
        for k in range(numCourses):
            for i in range(numCourses):
                for j in range(numCourses):
                    adj[i][j] = adj[i][j] or (adj[i][k] and adj[k][j])
        
        res = []
        for i, j in queries:
            res.append(adj[i][j])
        return res





        # topological

        # graph = [[] for i in range(numCourses)]
        # indegree = [0] * numCourses

        # for u, v in prerequisites:
        #     graph[u].append(v)
        #     indegree[v] += 1

        # queue = deque()

        # for i in range(len(indegree)):
        #     if indegree[i] == 0:
        #         queue.append(i)

        # preReq = [set() for i in range(numCourses)]
        
        # while queue:
        #     course = queue.popleft()
            
        #     for p in graph[course]:
        #         preReq[p].add(course)
        #         preReq[p].update(preReq[course])
                
        #         indegree[p] -= 1
        #         if indegree[p] == 0:
        #             queue.append(p)
        
        # res = []
        # for u, v in queries:
        #     res.append(u in preReq[v])
        # return res



        