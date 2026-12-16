from collections import deque 

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        graph = [[] for i in range(numCourses)]
        indegree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1
        
        queue = deque()
        for i in range(len(indegree)):
            if indegree[i] == 0:
                queue.append(i)
        
        res = []
        while queue:
            c = queue.popleft()
            res.append(c)

            for p in graph[c]:
                indegree[p] -= 1

                if indegree[p] == 0:
                    queue.append(p)
        
        if len(res) == numCourses:
            return res
        return []


        

                
        