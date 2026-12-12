class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:

        trusters = {} # {3: [1,2,4]}
        notJudge = set() # (1,2,4)

        for x, y in trust:
            notJudge.add(x)
            if y not in trusters:
                trusters[y] = []
            trusters[y].append(x)
        
        for person in range(1, n+1):
            if person not in notJudge:
                if person in trusters and set(trusters[person]) == notJudge:
                    return person
        
        return -1


        