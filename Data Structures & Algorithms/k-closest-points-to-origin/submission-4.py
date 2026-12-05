from math import sqrt
import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        heap = []
        res = []

        for x, y in points:
            d = sqrt((x)**2 + (y)**2)
            heap.append((d, x, y))
        
        heapq.heapify(heap)

        for i in range(k):
            res.append(heapq.heappop(heap)[1:])

        return res 


        