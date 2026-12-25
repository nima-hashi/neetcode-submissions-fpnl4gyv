class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        def bellmanFord(n, edges, start):
            cost = [float("inf")] * n
            cost[src] = 0

            for _ in range(k + 1):

                tmp = cost.copy()

                for f, t, p in flights:
                    if cost[f] != float('inf'):
                        newCost = cost[f] + p
                        if newCost < tmp[t]:
                            tmp[t] = newCost
                
                cost = tmp
            
            return -1 if cost[dst] == float("inf") else cost[dst]
        
        return bellmanFord(n, flights, src)



        