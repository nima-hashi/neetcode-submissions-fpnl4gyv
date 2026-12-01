class Solution:
    def findMin(self, nums: List[int]) -> int:

    
        if nums[0] < nums[-1]:
            res = nums[0]
            return res
        

        l = 0
        r = len(nums) - 1
        res = nums[0]

        while l <= r:
            if nums[l] < nums[r]:
                res = min(nums[l], res)
                break
            mid = l + ((r-l)//2)
            res = min(res, nums[mid])
            if nums[mid] >= nums[l]:
                l = mid + 1
            else:
                r = mid - 1
        return res
        