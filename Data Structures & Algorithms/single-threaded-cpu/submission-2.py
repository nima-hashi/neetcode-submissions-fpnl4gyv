import heapq

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        
        # sort tasks tasks[i] = [enqueueTimei, processingTimei, index]
        for i in range(len(tasks)):
            tasks[i].append(i)
        
        tasks.sort(key=lambda x: x[0])
        
        i = 0
        time = tasks[0][0]
        res = []
        minHeap = []

        while i < len(tasks) or minHeap:
            # Add all available tasks
            while i < len(tasks) and tasks[i][0] <= time:
                heapq.heappush(minHeap, [tasks[i][1], tasks[i][2]])
                i += 1
            
            if minHeap:
                processingTimei, index = heapq.heappop(minHeap)
                time += processingTimei
                res.append(index)
            else:
                time = tasks[i][0]
        return res


    
  #  [2,1],[3,3], [4,4],[4,1],[5,2]

            


        

        