import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:


        def minimumSpanningTree(graph, n):
            minHeap = [(0,0)] # edge cost, node
            visited = set()
            totalCost = 0

            while len(visited) < n:
                cost, node = heapq.heappop(minHeap)
                if node in visited:
                    continue

                visited.add(node)
                totalCost += cost

                # Calculate distances to every other point
                x, y = graph[node]

                for nei in range(n):
                    if nei not in visited:
                        x1, y1 = graph[nei]
                        weight = abs(x1 - x) + abs(y1 - y)
                        heapq.heappush(minHeap, (weight, nei))

            return totalCost
                
        

        return minimumSpanningTree(points, len(points))


        