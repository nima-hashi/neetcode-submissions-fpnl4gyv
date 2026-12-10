import heapq

class MedianFinder:

    def __init__(self):
        self.maxHeap = [] # first half of arr 
        self.minHeap = [] # second half of arr

    def addNum(self, num: int) -> None:

        heapq.heappush(self.maxHeap, -num)

        popped = -heapq.heappop(self.maxHeap) 
        heapq.heappush(self.minHeap, popped)


        if len(self.minHeap) > len(self.maxHeap) + 1:
            popped = heapq.heappop(self.minHeap) 
            heapq.heappush(self.maxHeap, -popped)


    def findMedian(self) -> float:

        arrLen = len(self.minHeap) + len(self.maxHeap)

        if len(self.minHeap) > len(self.maxHeap):
            return float(self.minHeap[0])
        return (-self.maxHeap[0] + self.minHeap[0]) / 2
        

        
        