class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
    
        res = 0
        l = 1
        r = max(piles)

        while l <= r:
            mid = l + ((r - l) // 2)

            c = 0
            for num in piles:
                c += math.ceil(num/mid)
            
            if c <= h:
                res = mid
                r = mid - 1
            else:
                l = mid + 1
        return res







