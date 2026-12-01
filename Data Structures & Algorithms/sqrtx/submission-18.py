class Solution:
    def mySqrt(self, x: int) -> int:

        l = 0
        r = x
        res = 0

        while l <= r:
            mid = l + ((r-l) // 2)
            if mid * mid == x:
                return mid
            elif mid * mid > x:
                r = mid - 1
            else:
                l = mid + 1
                res = mid
        return res






        # # bruteforce 

        # res = 0
        # for num in range(1, x + 1):
        #     if num * num > x:
        #         break
        #     res = num
        # return res
        