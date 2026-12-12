class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:

        outdegree = {}
        indegree = {}

        for i in range(1, n+1):
            outdegree[i] = []
            indegree[i] = []
        
        for x, y in trust:
            outdegree[x].append(y)
            indegree[y].append(x)
        
        for i in range(1, n+1):
            if not outdegree[i] and len(indegree[i]) == n-1:
                return i
        print(indegree, outdegree)
        return -1

        