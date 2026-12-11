import heapq

class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:

        hm = []
        for i in range(len(capital)):
            hm.append((capital[i], profits[i]))
        
        hm.sort(key=lambda x:x[0])

        heap = []

        j = 0
        for i in range(k):
            while j < len(hm) and hm[j][0] <= w:
                heapq.heappush(heap,-hm[j][1])
                j += 1

            if not heap:
                break
            
            w += -heapq.heappop(heap)
        
        return w

        
        