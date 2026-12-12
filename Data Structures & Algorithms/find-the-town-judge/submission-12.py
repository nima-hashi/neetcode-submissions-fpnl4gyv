class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:

        #sol 3

        outdegree = [0] * (n + 1)
        indegree = [0] * (n + 1)

        for x, y in trust:
            outdegree[x] += 1
            indegree[y] += 1
        
        for i in range(n+1):
            if outdegree[i] == 0 and indegree[i] == n-1:
                return i
        return -1



        
        # sol 2 
        # outdegree = {}
        # indegree = {}

        # for i in range(1, n+1):
        #     outdegree[i] = []
        #     indegree[i] = []
        
        # for x, y in trust:
        #     outdegree[x].append(y)
        #     indegree[y].append(x)
        
        # for i in range(1, n+1):
        #     if not outdegree[i] and len(indegree[i]) == n-1:
        #         return i
        # print(indegree, outdegree)
        # return -1


        #sol 1
        # trusters = {} # {3: [1,2,4]}
        # notJudge = set() # (1,2,4)

        # for x, y in trust:
        #     notJudge.add(x)
        #     if y not in trusters:
        #         trusters[y] = []
        #     trusters[y].append(x)
        
        # for person in range(1, n+1):
        #     if person not in notJudge:
        #         if person in trusters and set(trusters[person]) == notJudge:
        #             return person
        
        # return -1


        
        