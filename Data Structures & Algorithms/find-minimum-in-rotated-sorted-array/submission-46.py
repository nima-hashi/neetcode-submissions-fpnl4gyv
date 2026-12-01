class Solution:
    def findMin(self, nums: List[int]) -> int:

        l = 0
        r = len(nums) - 1

        while l < r:
            mid = l + ((r-l)//2)
            if nums[mid] < nums[r]:
                r = mid
            else:
                l = mid + 1
        return nums[l]



        # l = 0
        # r = len(nums) - 1
        # res = nums[0]

        # while l <= r:
        #     if nums[l] < nums[r]:
        #         res = min(nums[l], res)
        #         break
        #     mid = l + ((r-l)//2)
        #     res = min(res, nums[mid])
        #     if nums[mid] >= nums[l]:
        #         l = mid + 1
        #     else:
        #         r = mid - 1
        # return res
        