class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:

        # find the peak
        # l = 0
        # r = mountainArr.length() - 1
        # while l < r:
        #     mid = l + ((r-l)//2)
        #     if mountainArr.get(mid) < mountainArr.get(mid + 1):
        #         l = mid + 1
        #     else:
        #         r = mid
        # peak = l

        l = 1
        r = mountainArr.length() - 2
        while l <= r:
            m = l + ((r-l)//2)
            left = mountainArr.get(m - 1)
            mid = mountainArr.get(m)
            right =mountainArr.get(m + 1)

            if left < mid < right:
                l = m + 1
            elif left > mid > right:
                r = m - 1
            else:
                break
        peak = m

        # bs on left

        l = 0
        r = peak
        while l <= r:
            mid = l + ((r-l)//2)
            if mountainArr.get(mid) == target:
                return mid
            if mountainArr.get(mid) > target:
                r = mid - 1
            else:
                l = mid + 1
        
        # bs on right

        l = peak + 1
        r = mountainArr.length() - 1
        while l <= r:
            mid = l + ((r-l)//2)
            if mountainArr.get(mid) == target:
                return mid
            if mountainArr.get(mid) < target:
                r = mid - 1
            else:
                l = mid + 1
        return -1





