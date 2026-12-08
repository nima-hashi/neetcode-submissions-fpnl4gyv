import heapq

class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:

        heap = []
        if a > 0:
            heapq.heappush(heap, [-a, "a"])
        if b > 0:
            heapq.heappush(heap, [-b, "b"])
        if c > 0:
            heapq.heappush(heap, [-c, "c"])

        res = []

        while heap:
            count, letter = heapq.heappop(heap) 

            # Would adding this letter create three in a row?
            if len(res) >= 2 and res[-1] == letter and res[-2] == letter:
                # No other letter available to break the sequence
                if not heap:
                    break
                
                # Use the second most frequent letter instead
                count2, letter2 = heapq.heappop(heap) 
                res.append(letter2)

                # add 2nd most freq back to heap if valid
                if count2 + 1 < 0:
                    heapq.heappush(heap, [count2 + 1, letter2])
                
                if count < 0:
                    heapq.heappush(heap, [count , letter])
            
            else:
                res.append(letter)
                if count + 1 < 0:
                    heapq.heappush(heap, [count + 1, letter])
                
        return "".join(res)
    


