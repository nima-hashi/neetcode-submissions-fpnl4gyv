import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        maxHeap = [] 
        for weight in stones:
            heapq.heappush(maxHeap, -weight)
        
        while len(maxHeap) > 1:
            firstLargest = -heapq.heappop(maxHeap)
            secondLargest = -heapq.heappop(maxHeap)

            newWeight = firstLargest - secondLargest
            if newWeight > 0:
                heapq.heappush(maxHeap, -newWeight)
        
        if maxHeap:
            return -maxHeap[0]
        return 0

        