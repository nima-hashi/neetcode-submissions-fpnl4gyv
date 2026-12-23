import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        graph = [[] for i in range(n+1)]

        for u, v, t in times:
            graph[u].append((v,t))
        
        def dijkstra(graph, start, n): 

            dist = [float("inf")] * (n+1)
            dist[start] = 0

            minHeap = [(0, start)]

            while minHeap:
                d, node = heapq.heappop(minHeap)
                if d > dist[node]:
                    continue
                for nei, weight in graph[node]:
                    newDist = d + weight
                    if newDist < dist[nei]:
                        dist[nei] = newDist
                        heapq.heappush(minHeap, (newDist, nei))
            
            return dist

        dist = dijkstra(graph, k, n)

        time = max(dist[1:])
        return time if time != float("inf") else -1




        



        [[], [(2,1), (4,4)], [(3,1)], [(4,1)], [], []]