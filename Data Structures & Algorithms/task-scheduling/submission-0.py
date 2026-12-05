import heapq
from collections import deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        freq = {} 
        for letter in tasks:
            freq[letter] = freq.get(letter, 0) + 1
        
        maxHeap = []
        for f in freq.values():
            heapq.heappush(maxHeap, -f)
        
        queue = deque([])

        time = 0

        while queue or maxHeap:
            time += 1
            if maxHeap:
                val = -heapq.heappop(maxHeap) - 1

                if val != 0:
                    queue.append([-val, time + n])
                
            if queue and queue[0][1] == time:
                v = queue.popleft()[0]
                heapq.heappush(maxHeap, v)
                
        return time
                
        