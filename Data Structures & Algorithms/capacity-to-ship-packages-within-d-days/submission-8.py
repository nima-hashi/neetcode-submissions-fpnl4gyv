class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:

        l = max(weights)
        r = sum(weights)
        res = r

        while l <= r:
            weightCap = l + ((r-l) // 2)
            daysNeeded = 1
            curWeight = 0

            for num in weights:
                if curWeight + num > weightCap:
                    daysNeeded += 1
                    curWeight = 0
                curWeight += num
            
            if daysNeeded <= days:
                r = weightCap - 1
                res = min(res, weightCap)
            else:
                l = weightCap + 1
        return res



        