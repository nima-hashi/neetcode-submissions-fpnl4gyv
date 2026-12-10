import heapq

class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:

        trips.sort(key=lambda x: x[1])
        endMinHeap = [] # end, numPassengers
        passengers = 0

        for numPassengers, start, end in trips:
            while endMinHeap and endMinHeap[0][0] <= start:
                passengers -= endMinHeap[0][1]
                heapq.heappop(endMinHeap)
            
            passengers += numPassengers
            if passengers > capacity:
                return False

            heapq.heappush(endMinHeap, [end, numPassengers])
        return True
        