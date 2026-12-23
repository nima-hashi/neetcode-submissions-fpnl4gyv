class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        n = len(points)
        graph = {i:[] for i in range(n)}
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i+1, n):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                graph[i].append((dist, j))
                graph[j].append((dist, i))
        
        def minimumSpanningTree(graph, n):
            cost = 0
            minHeap = [(0,0)] # cost, node
            visit = set()

            while len(visit) < n:
                c, node = heapq.heappop(minHeap)
                
                if node in visit:
                    continue
                
                visit.add(node)
                cost += c

                for weight, nei in graph[node]:
                    if nei not in visit:
                        heapq.heappush(minHeap, (weight, nei))
            
            return cost
        
        return minimumSpanningTree(graph, n)



        