import heapq

class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:

        path = [0] * 1001
        for numPassengers, start, end in trips:
            path[start] += numPassengers
            path[end] -= numPassengers
        
        total = 0
        for num in path:
            total += num
            if total > capacity:
                return False
        return True


        # trips.sort(key=lambda x: x[1])
        # endMinHeap = [] # end, numPassengers
        # passengers = 0

        # for numPassengers, start, end in trips:
        #     while endMinHeap and endMinHeap[0][0] <= start:
        #         passengers -= endMinHeap[0][1]
        #         heapq.heappop(endMinHeap)
            
        #     passengers += numPassengers
        #     if passengers > capacity:
        #         return False

        #     heapq.heappush(endMinHeap, [end, numPassengers])
        # return True
        