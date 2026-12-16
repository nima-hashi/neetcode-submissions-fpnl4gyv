from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        graph = [[] for i in range(numCourses)]
        indegree = [0] * numCourses

        for u, v in prerequisites:
            graph[v].append(u)   
            indegree[u] += 1  
        
        queue = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
        
        res = []
        while queue:
            v = queue.popleft()
            res.append(v)

            for prereq in graph[v]:
                indegree[prereq] -= 1
                if indegree[prereq] == 0:
                    queue.append(prereq)
        
        if len(res) == numCourses:
            return True
        
        return False

            