import heapq

class Solution:
    def reorganizeString(self, s: str) -> str:

        heap = []
        freq = {}

        for letter in s:
            freq[letter] = freq.get(letter, 0) + 1
        
        # if max(freq.values()) > ((len(s) + 1) // 2):
        #     return ""

        for k, v in freq.items():
            heapq.heappush(heap, [-v, k])
        
        string = []
        prev = None


        while heap or prev:
            
            if prev and not heap:
                return ""
            count, mostFreq = heapq.heappop(heap)
            string.append(mostFreq)
            count += 1

            if prev:
                heapq.heappush(heap, prev)
            
            if count < 0:
                prev = [count, mostFreq]
            
            else:
                prev = None


        return "".join(string)

        
        










        