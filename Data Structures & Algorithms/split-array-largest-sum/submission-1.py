class Solution:

    def splitArray(self, nums: List[int], k: int) -> int:
        l = max(nums)
        r = sum(nums)
        res = r

        while l <= r:
            mid = l + ((r-l) // 2)

            curSum = 0
            subarr = 1

            for num in nums:
                if curSum + num > mid:
                    curSum = 0
                    subarr += 1
                curSum += num
            
            if subarr <= k:
                res = mid
                r = mid - 1
            else:
                l = mid + 1
        return res


        