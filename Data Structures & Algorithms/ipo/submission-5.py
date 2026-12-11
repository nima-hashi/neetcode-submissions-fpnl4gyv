import heapq

class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:

        sortedCapital = [] # (capital, profit) # minHeap
        curMaxProfit = [] # max profs we can afford so far #max heap

        for i in range(len(profits)):
            heapq.heappush(sortedCapital, (capital[i], profits[i]))
        
        for i in range(k):
            while sortedCapital and sortedCapital[0][0] <= w:
                popped = heapq.heappop(sortedCapital)
                heapq.heappush(curMaxProfit, -popped[1])

            if not curMaxProfit:
                break
            
            w += -heapq.heappop(curMaxProfit)

        return w

        
    


        