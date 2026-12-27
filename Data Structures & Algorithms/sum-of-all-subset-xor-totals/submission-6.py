class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:

        res = 0
        n = len(nums)

        for num in nums:
            res |= num
        return res * (2**(n-1))



        # subsets = []
        
        # def dfs(i, total):
           
            
        #     if i == len(nums):
        #         return total
        #         #subsets.append(path[:])
        #         #return
            
        #     # with
        #     #path.append(nums[i])
        #     return (dfs(i + 1,  total ^ nums[i]) +

        #     # without
        #     #path.pop()
        #     dfs(i + 1, total))
        
        # return dfs(0, 0)
        # #return total

        # # result = 0

        # # for s in subsets:
        # #     xor = 0
        # #     for num in s:
        # #         xor ^= num
        # #     result += xor
        
        # # return result


    

