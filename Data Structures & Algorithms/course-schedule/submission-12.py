from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # graph = [[] for i in range(numCourses)]

        # for course, prereq in prerequisites:
        #     graph[course].append(prereq)   
        
        # path = set()

        # def dfs(i):
        #     # Found a cycle
        #     if i in path:
        #         return False
            
        #     # No prerequisites left
        #     if not graph[i]:
        #         return True

        #     path.add(i)

        #     for c in graph[i]:
        #         if not dfs(c):
        #             return False
        #     path.remove(i)

        #     # Mark as completed
        #     graph[i] = []
        #     return True
        
        # for i in range(numCourses):
        #     if not dfs(i):
        #         return False
        # return True





        graph = [[] for i in range(numCourses)]
        indegree = [0] * numCourses

        for u, v in prerequisites:
            graph[u].append(v)   
            indegree[v] += 1  
        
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

            